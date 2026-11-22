package com.metroidvania.screens;

import com.badlogic.gdx.math.Vector2;
import com.badlogic.gdx.graphics.glutils.ShapeRenderer;
import com.metroidvania.combat.Projectile;
import java.util.ArrayList;
import java.util.Iterator;
import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.Preferences;
import com.badlogic.gdx.ScreenAdapter;
import com.badlogic.gdx.graphics.GL20;
import com.badlogic.gdx.graphics.OrthographicCamera;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.Animation;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.graphics.g2d.TextureRegion;
import com.badlogic.gdx.Input;
import com.badlogic.gdx.maps.MapObject;
import com.badlogic.gdx.maps.MapLayer;
import com.badlogic.gdx.maps.tiled.TiledMap;
import com.badlogic.gdx.maps.objects.RectangleMapObject;
import com.badlogic.gdx.math.Rectangle;
import com.badlogic.gdx.utils.viewport.FitViewport;
import com.metroidvania.characters.Player;
import com.metroidvania.physics.CollisionManager;
import com.metroidvania.world.CompatibleTmxMapLoader;
import com.metroidvania.world.GameMapRenderer;
import com.metroidvania.world.MapCatalog;
import com.badlogic.gdx.math.Vector2;
import com.metroidvania.characters.BasicEnemy;
import com.metroidvania.ui.HUD;
import com.metroidvania.doors.AnimatedDoor;
import com.metroidvania.characters.AeralithBoss;

public class GameScreen extends ScreenAdapter {

    private static final float VIEW_WIDTH = 512f;
    private static final float WORLD_HEIGHT = 320f;
    private static final float GROUND_HEIGHT = 60f;
    private static final float PLAYER_SIZE = 64f;

    private static final float CAPSULE_X = 96f;
    private static final float CAPSULE_WIDTH = 96f;
    private static final float CAPSULE_HEIGHT = 128f;
    private static final float PLAYER_START_X = 112f;
    private static final float PLAYER_EXIT_X = 224f;
    private static final float PLAYER_EXIT_START_TIME = 2.30f;
    private final AnimatedDoor a01Door;
    private final AnimatedDoor a02LeftDoor;
    private final AnimatedDoor a02RightDoor;

    private static final String INTRO_PREFERENCE = "a01_wake_capsule_intro_seen";

    private final SpriteBatch batch;
    private TiledMap map;
    private GameMapRenderer mapRenderer;
    private final Player player;
    private final ArrayList<BasicEnemy> enemies = new ArrayList<>();
    private AeralithBoss boss;
    private boolean aeralithDefeated = false;
    private final FitViewport viewport;
    private final Preferences preferences;

    private final Texture capsuleTexture;
    private final Texture terminalTexture;
    private final Texture steamTexture;
    private final TextureRegion[] capsuleFrames;
    private final Animation<TextureRegion> terminalAnimation;
    private final Animation<TextureRegion> steamAnimation;
    private final HUD hud;

    private float introTime = 0f;
    private float animationTime = 0f;
    private float transitionCooldown = 0f;
    private boolean transitionLocked = false;
    private float mapWidth;
    private float mapHeight;
    private boolean waitingForMovementRelease;
    private int[] worldLayers = new int[0];
    private int[] foregroundLayers = new int[0];
    private String mapPath = "maps/Zone01_salle01/A01.tmx";
    private boolean introActive;
    private CollisionManager collisionManager;
    private final ArrayList<Projectile> projectiles = new ArrayList<>();
    private final ShapeRenderer shapeRenderer;

    public GameScreen() {
        batch = new SpriteBatch();
        hud = new HUD();
        shapeRenderer = new ShapeRenderer();
        a01Door = new AnimatedDoor();
        a02LeftDoor = new AnimatedDoor("sprites/doors/a02/a02_door_left_");
        a02RightDoor = new AnimatedDoor("sprites/doors/a02/a02_door_right_");
        map = new CompatibleTmxMapLoader().load(mapPath);
        collisionManager = new CollisionManager(map);
        mapRenderer = new GameMapRenderer(map);
        updateMapDimensions();
        updateLayerGroups();

        preferences = Gdx.app.getPreferences("ORPHEUS");
        introActive = true;
        player = new Player(introActive ? PLAYER_START_X : PLAYER_EXIT_X, GROUND_HEIGHT);
        player.setCollisionManager(collisionManager);
        if (preferences.getBoolean("aeralithDefeated", false)) {
            player.unlockDoubleJump();
        }
        spawnEnemies();
        spawnBoss();

        capsuleTexture = loadNearest("sprites/zone1/animations/objects/wake_capsule_4f/capsule_wakeup_4f_v001.png");
        terminalTexture = loadNearest("sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.png");
        steamTexture = loadNearest("sprites/zone1/animations/objects/steam_vent_4f/steam_4f_v001.png");

        capsuleFrames = TextureRegion.split(capsuleTexture, 96, 128)[0];
        terminalAnimation = new Animation<>(0.22f, TextureRegion.split(terminalTexture, 48, 48)[0]);
        terminalAnimation.setPlayMode(Animation.PlayMode.LOOP);
        steamAnimation = new Animation<>(1f / 6f, TextureRegion.split(steamTexture, 16, 32)[0]);
        steamAnimation.setPlayMode(Animation.PlayMode.LOOP);

        // These TMX groups document and preview the sprites in Tiled. The game
        // renders them here so the wake-up sequence can play once instead of looping.
        setLayerVisible("IntroSequence", false);
        setLayerVisible("AnimatedProps", false);

        viewport = new FitViewport(VIEW_WIDTH, WORLD_HEIGHT);
        viewport.apply();
        OrthographicCamera camera = (OrthographicCamera) viewport.getCamera();
        camera.position.set(VIEW_WIDTH / 2f, WORLD_HEIGHT / 2f, 0f);
        camera.update();
    }

    private Texture loadNearest(String path) {
        Texture texture = new Texture(Gdx.files.internal(path));
        texture.setFilter(Texture.TextureFilter.Nearest, Texture.TextureFilter.Nearest);
        return texture;
    }

    private void setLayerVisible(String name, boolean visible) {
        MapLayer layer = map.getLayers().get(name);
        if (layer != null)
            layer.setVisible(visible);
    }

    @Override
    public void render(float delta) {
        float safeDelta = Math.min(delta, 1f / 30f);
        animationTime += safeDelta;

        if (player.isDead() && Gdx.input.isKeyJustPressed(Input.Keys.R)) {
            restartGame();
        }

        Iterator<Projectile> iterator = projectiles.iterator();

        while (iterator.hasNext()) {

            Projectile projectile = iterator.next();

            projectile.update(safeDelta);

            if (projectile.isActive()) {

                for (BasicEnemy enemy : enemies) {

                    if (enemy.isDead()) {
                        continue;
                    }

                    Rectangle enemyBounds = new Rectangle(
                            enemy.getPosition().x,
                            enemy.getPosition().y,
                            enemy.getWidth(),
                            enemy.getHeight());

                    if (projectile.getBounds().overlaps(enemyBounds)) {

                        enemy.takeDamage(projectile.getDamage());
                        projectile.deactivate();

                        break;
                    }
                }
            }

            // Collision des projectiles avec Aeralith
            if (projectile.isActive() && boss != null && !boss.isDead()) {

                Rectangle bossBounds = new Rectangle(
                        boss.getPosition().x,
                        boss.getPosition().y,
                        boss.getWidth(),
                        boss.getHeight());

                if (projectile.getBounds().overlaps(bossBounds)) {
                    boss.takeDamage(projectile.getDamage());
                    projectile.deactivate();

                    if (boss.isDead()) {

                        aeralithDefeated = true;

                        player.unlockDoubleJump();

                        Gdx.app.log("Aeralith", "Boss defeated!");
                        Gdx.app.log("Player", "Double jump unlocked!");
                    }
                }
            }

            if (!projectile.isActive()
                    || projectile.getPosition().x < 0
                    || projectile.getPosition().x > mapWidth) {

                iterator.remove();
            }
        }

        if (!introActive) {

            for (BasicEnemy enemy : enemies) {

                if (!enemy.isDead()) {
                    enemy.update(safeDelta);
                }
            }
        }

        if (!introActive && boss != null && !boss.isDead()) {
            boss.update(safeDelta);
        }

        if (!introActive) {
            checkEnemyContact();
            checkBossContact();
        }

        if (introActive) {
            introTime += safeDelta;
            if (introTime < PLAYER_EXIT_START_TIME) {
                player.updateIntroIdle(safeDelta);
            } else if (player.walkOut(safeDelta, PLAYER_EXIT_X)) {
                introActive = false;
                preferences.putBoolean(INTRO_PREFERENCE, true).flush();
            }
        } else {

            if (!waitingForMovementRelease && !player.isDead() && Gdx.input.isKeyJustPressed(Input.Keys.F)) {
                shoot();
            }

            if (waitingForMovementRelease) {
                player.updateIntroIdle(safeDelta);
                if (!player.hasHorizontalInput())
                    waitingForMovementRelease = false;
            } else {
                player.update(safeDelta, mapWidth);
            }

            if (isA01Map()) {
                float playerCenterX = player.getPosition().x + player.getWidth() / 2f;

                boolean playerNearby = playerCenterX >= 600f;

                a01Door.update(safeDelta, playerNearby);
            }

            if ("A02".equals(map.getProperties().get("room_id", String.class))) {

                float playerCenterX = player.getPosition().x + player.getWidth() / 2f;

                // Porte gauche : ouverture à l'approche
                a02LeftDoor.update(safeDelta, playerCenterX <= 160f);

                // Porte droite : ouverture uniquement après la victoire
                a02RightDoor.update(
                        safeDelta,
                        aeralithDefeated && playerCenterX >= 600f);
            }

            transitionCooldown = Math.max(0f, transitionCooldown - safeDelta);

            if (!player.isDead()) {
                collectOverlappingItems();
                activateNearbyTerminals();
            }

            if (transitionLocked && !isPlayerInsideTransition()) {
                transitionLocked = false;
            }

            if (!player.isDead() && !transitionLocked && transitionCooldown == 0f) {
                enterOverlappingTransition();
            }
        }

        viewport.apply();
        OrthographicCamera camera = (OrthographicCamera) viewport.getCamera();
        float halfView = VIEW_WIDTH / 2f;
        float playerCenterX = player.getPosition().x + 32f;
        camera.position.x = clamp(playerCenterX, halfView, Math.max(halfView, mapWidth - halfView));
        float halfHeight = WORLD_HEIGHT / 2f;
        float playerCenterY = player.getPosition().y + PLAYER_SIZE / 2f;
        camera.position.y = clamp(playerCenterY, halfHeight, Math.max(halfHeight, mapHeight - halfHeight));
        camera.update();

        batch.setProjectionMatrix(camera.combined);
        mapRenderer.setView(camera);

        Gdx.gl.glClearColor(0.025f, 0.045f, 0.075f, 1f);
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT);

        if (worldLayers.length > 0)
            mapRenderer.render(worldLayers);

        batch.begin();

        if (isA01Map()) {
            drawCapsule();
            drawAnimatedProps();
        }

        if (isA01Map()) {
            a01Door.render(batch, 0f, 0f, 768f, 320f);
        }

        if ("A02".equals(map.getProperties().get("room_id", String.class))) {
            a02LeftDoor.render(batch, 0f, 0f, 768f, 320f);
            a02RightDoor.render(batch, 0f, 0f, 768f, 320f);
        }

        if (!introActive || introTime >= 1.35f) {
            player.render(batch);
        }

        if (!introActive) {

            for (BasicEnemy enemy : enemies) {

                if (!enemy.isDead()) {
                    enemy.render(batch);
                }
            }
        }

        if (!introActive && boss != null && !boss.isDead()) {
            boss.render(batch);
        }

        batch.end();

        shapeRenderer.setProjectionMatrix(camera.combined);

        shapeRenderer.begin(ShapeRenderer.ShapeType.Filled);

        shapeRenderer.setColor(0f, 0.9f, 1f, 1f);

        for (Projectile projectile : projectiles) {

            shapeRenderer.circle(projectile.getPosition().x + projectile.getWidth() / 2f,
                    projectile.getPosition().y + projectile.getHeight() / 2f, projectile.getWidth() / 2f);

        }

        shapeRenderer.end();

        if (foregroundLayers.length > 0)
            mapRenderer.render(foregroundLayers);

        hud.render(player);
    }

    private void spawnEnemies() {

        for (BasicEnemy enemy : enemies) {
            enemy.dispose();
        }

        enemies.clear();

        if (!isA01Map()) {
            return;
        }

        BasicEnemy mite1 = new BasicEnemy(
                new Vector2(256f, 60f), 32f, 32f, 3);
        mite1.setCollisionManager(collisionManager);
        mite1.setPatrolBounds(240f, 300f);
        enemies.add(mite1);

        BasicEnemy mite2 = new BasicEnemy(
                new Vector2(384f, 108f), 32f, 32f, 3);
        mite2.setCollisionManager(collisionManager);
        mite2.setPatrolBounds(360f, 408f);
        enemies.add(mite2);

        BasicEnemy mite3 = new BasicEnemy(
                new Vector2(560f, 60f), 32f, 32f, 3);
        mite3.setCollisionManager(collisionManager);
        mite3.setPatrolBounds(500f, 590f);
        enemies.add(mite3);
    }

    private void spawnBoss() {

        if (boss != null) {
            boss.dispose();
            boss = null;
        }

        if (!"A02".equals(map.getProperties().get("room_id", String.class))) {
            return;
        }

        // Ne pas faire réapparaître Aeralith pendant cette partie
        if (aeralithDefeated) {
            return;
        }

        boss = new AeralithBoss(new Vector2(380f, 120f));
    }

    private void checkEnemyContact() {

        if (player.isDead()) {
            return;
        }

        Rectangle playerBounds = new Rectangle(
                player.getPosition().x,
                player.getPosition().y,
                player.getWidth(),
                player.getHeight());

        for (BasicEnemy enemy : enemies) {

            if (enemy.isDead()) {
                continue;
            }

            Rectangle enemyBounds = new Rectangle(
                    enemy.getPosition().x,
                    enemy.getPosition().y,
                    enemy.getWidth(),
                    enemy.getHeight());

            if (playerBounds.overlaps(enemyBounds)) {
                player.takeDamage(enemy.getDamage());
            }
        }
    }

    private void checkBossContact() {

        if (player.isDead() || boss == null || boss.isDead()) {
            return;
        }

        Rectangle playerBounds = new Rectangle(
                player.getPosition().x,
                player.getPosition().y,
                player.getWidth(),
                player.getHeight());

        Rectangle bossBounds = new Rectangle(
                boss.getPosition().x,
                boss.getPosition().y,
                boss.getWidth(),
                boss.getHeight());

        if (playerBounds.overlaps(bossBounds)) {
            player.takeDamage(boss.getDamage());
        }
    }

    private void restartGame() {

        player.respawn(PLAYER_EXIT_X, GROUND_HEIGHT);

        for (BasicEnemy enemy : enemies) {
            enemy.reset();
        }

        projectiles.clear();

        Gdx.app.log("GameScreen", "Player respawned.");
    }

    private void shoot() {

        int direction = player.isFacingLeft() ? -1 : 1;

        float spawnX = player.getPosition().x + (direction > 0 ? player.getWidth() : -8f);

        float spawnY = player.getPosition().y + (player.isCrouching() ? 20f : player.getHeight() / 2f + 6f);

        Projectile projectile = new Projectile(new Vector2(spawnX, spawnY), direction);

        projectile.setCollisionManager(collisionManager);

        projectiles.add(projectile);

        player.triggerShootAnimation();

    }

    private void drawCapsule() {
        int frame;
        if (!introActive)
            frame = 3;
        else if (introTime < 0.80f)
            frame = 0;
        else if (introTime < 1.10f)
            frame = 1;
        else if (introTime < 1.40f)
            frame = 2;
        else
            frame = 3;

        batch.setColor(1f, 1f, 1f, 1f);
        batch.draw(capsuleFrames[frame], CAPSULE_X, GROUND_HEIGHT, CAPSULE_WIDTH, CAPSULE_HEIGHT);
    }

    private void drawAnimatedProps() {
        batch.setColor(1f, 1f, 1f, 1f);
        batch.draw(terminalAnimation.getKeyFrame(animationTime), 320f, GROUND_HEIGHT, 48f, 48f);
        batch.draw(steamAnimation.getKeyFrame(animationTime), 512f, GROUND_HEIGHT, 16f, 32f);

        if (introActive && introTime >= 1.20f && introTime < 2.60f) {
            float fadeIn = Math.min(1f, (introTime - 1.20f) / 0.25f);
            float fadeOut = Math.min(1f, (2.60f - introTime) / 0.40f);
            float alpha = Math.max(0f, Math.min(fadeIn, fadeOut));
            batch.setColor(1f, 1f, 1f, alpha);
            batch.draw(steamAnimation.getKeyFrame(introTime - 1.20f), CAPSULE_X + 80f,
                    GROUND_HEIGHT, 16f, 32f);
            batch.setColor(1f, 1f, 1f, 1f);
        }
    }

    private void updateLayerGroups() {
        java.util.ArrayList<Integer> world = new java.util.ArrayList<>();
        java.util.ArrayList<Integer> foreground = new java.util.ArrayList<>();
        for (int i = 0; i < map.getLayers().size(); i++) {
            MapLayer layer = map.getLayers().get(i);
            boolean isForeground = layer.getName() != null && layer.getName().startsWith("Foreground");
            (isForeground ? foreground : world).add(i);
        }
        worldLayers = world.stream().mapToInt(Integer::intValue).toArray();
        foregroundLayers = foreground.stream().mapToInt(Integer::intValue).toArray();
    }

    private void updateMapDimensions() {
        int tilesWide = map.getProperties().get("width", Integer.class);
        int tilesHigh = map.getProperties().get("height", Integer.class);
        int tileWidth = map.getProperties().get("tilewidth", Integer.class);
        int tileHeight = map.getProperties().get("tileheight", Integer.class);
        mapWidth = tilesWide * tileWidth;
        mapHeight = tilesHigh * tileHeight;
    }

    private boolean isA01Map() {
        return "A01".equals(map.getProperties().get("room_id", String.class));
    }

    private static float clamp(float value, float min, float max) {
        return Math.max(min, Math.min(max, value));
    }

    private void collectOverlappingItems() {
        forEachMapObject(object -> {
            String action = MapCatalog.property(object, "action");
            if (!"collect_security_key_a".equals(action) || preferences.getBoolean("securityKeyA", false))
                return;
            if (overlapsPlayer(object)) {
                preferences.putBoolean("securityKeyA", true).flush();
                Gdx.app.log("GameScreen", "Security key A collected.");
            }
        });
    }

    private void activateNearbyTerminals() {
        if (!Gdx.input.isKeyJustPressed(Input.Keys.E))
            return;
        forEachMapObject(object -> {
            if (!"activate_elevator_network".equals(MapCatalog.property(object, "action")))
                return;
            if (!overlapsPlayer(object, 96f) || !preferences.getBoolean("securityKeyA", false))
                return;
            preferences.putBoolean("elevator_power", true).flush();
            Gdx.app.log("GameScreen", "Elevator network activated.");
        });
    }

    private boolean isPlayerInsideTransition() {

        final boolean[] inside = { false };

        forEachMapObject(object -> {

            if (object.getName() == null ||
                    !object.getName().startsWith("Exit")) {
                return;
            }

            if (overlapsPlayer(object)) {
                inside[0] = true;
            }

        });

        return inside[0];
    }

    private void enterOverlappingTransition() {

        if (isA01Map() && !a01Door.isOpen()) {
            return;
        }

        final MapObject[] selected = { null };
        forEachMapObject(object -> {
            if (selected[0] != null || object.getName() == null || !object.getName().startsWith("Exit"))
                return;
            if (MapCatalog.property(object, "destination") == null || !overlapsPlayer(object))
                return;
            String requirement = MapCatalog.property(object, "requires");
            if ("elevator_power".equals(requirement) && !preferences.getBoolean("elevator_power", false))
                return;
            if ("securityKeyA".equals(requirement) && !preferences.getBoolean("securityKeyA", false))
                return;
            selected[0] = object;
        });
        if (selected[0] == null)
            return;

        MapObject transition = selected[0];
        String handoff = MapCatalog.property(transition, "handoff");
        String destination = MapCatalog.property(transition, "destination");
        String connector = MapCatalog.property(transition, "connector_map");
        String arrivalAnchor = MapCatalog.property(transition, "arrival_anchor");
        String destinationPath;

        if ("corridor_map".equals(handoff)) {
            if (connector == null || connector.isBlank())
                connector = MapCatalog.property(transition, "connector_id");
            destinationPath = MapCatalog.connectorPath(connector);
        } else if ("room_map".equals(handoff)) {
            String roomMap = MapCatalog.property(transition, "room_map");
            destinationPath = roomMap == null ? null : (roomMap.startsWith("maps/") ? roomMap : "maps/" + roomMap);
        } else if ("elevator_station_transfer".equals(handoff)) {
            if (connector == null || connector.isBlank())
                connector = MapCatalog.property(transition, "connector_id");
            destinationPath = MapCatalog.roomPath(destination);
            arrivalAnchor = MapCatalog.elevatorArrivalAnchor(connector, destination);
        } else {
            destinationPath = MapCatalog.roomPath(destination);
        }

        if (destinationPath == null || arrivalAnchor == null || arrivalAnchor.isBlank()) {
            Gdx.app.error("GameScreen", "No map or arrival anchor for transition " + transition.getName());
            return;
        }
        loadMapAtAnchor(destinationPath, arrivalAnchor);
    }

    private void loadMapAtAnchor(String nextMapPath, String anchorId) {
        TiledMap nextMap;
        try {
            nextMap = new CompatibleTmxMapLoader().load(nextMapPath);
        } catch (RuntimeException exception) {
            Gdx.app.error("GameScreen", "Could not load map " + nextMapPath, exception);
            return;
        }
        float[] spawn = MapCatalog.findAnchor(nextMap, anchorId, PLAYER_SIZE);
        if (spawn == null) {
            nextMap.dispose();
            Gdx.app.error("GameScreen", "Arrival anchor " + anchorId + " not found in " + nextMapPath);
            return;
        }

        mapRenderer.dispose();
        map.dispose();
        map = nextMap;
        collisionManager.setMap(map);
        mapPath = nextMapPath;
        projectiles.clear();
        mapRenderer = new GameMapRenderer(map);
        setLayerVisible("IntroSequence", false);
        setLayerVisible("AnimatedProps", false);
        updateMapDimensions();
        updateLayerGroups();
        spawnEnemies();
        spawnBoss();
        player.setMapPosition(Math.max(0f, Math.min(mapWidth - PLAYER_SIZE, spawn[0])), spawn[1]);
        introActive = false;
        waitingForMovementRelease = true;
        transitionLocked = true;
        transitionCooldown = 0.35f;
        Gdx.app.log("GameScreen", "Entered " + nextMapPath + " at " + anchorId);
    }

    private void forEachMapObject(java.util.function.Consumer<MapObject> consumer) {
        for (int i = 0; i < map.getLayers().size(); i++) {
            MapLayer layer = map.getLayers().get(i);
            for (int j = 0; j < layer.getObjects().getCount(); j++)
                consumer.accept(layer.getObjects().get(j));
        }
    }

    private boolean overlapsPlayer(MapObject object) {
        return overlapsPlayer(object, 0f);
    }

    private boolean overlapsPlayer(MapObject object, float margin) {
        if (!(object instanceof RectangleMapObject rectangleObject))
            return false;
        Rectangle playerBounds = new Rectangle(player.getPosition().x, player.getPosition().y, PLAYER_SIZE,
                PLAYER_SIZE);
        Rectangle target = rectangleObject.getRectangle();
        return playerBounds.overlaps(new Rectangle(target.x - margin, target.y - margin,
                target.width + margin * 2f, target.height + margin * 2f));
    }

    @Override
    public void resize(int width, int height) {
        viewport.update(width, height, true);
    }

    @Override
    public void dispose() {
        player.dispose();
        for (BasicEnemy enemy : enemies) {
            enemy.dispose();
        }

        enemies.clear();
        if (boss != null) {
            boss.dispose();
        }
        capsuleTexture.dispose();
        terminalTexture.dispose();
        steamTexture.dispose();
        mapRenderer.dispose();
        map.dispose();
        batch.dispose();
        shapeRenderer.dispose();
        hud.dispose();
        a01Door.dispose();
        a02LeftDoor.dispose();
        a02RightDoor.dispose();
    }
}
