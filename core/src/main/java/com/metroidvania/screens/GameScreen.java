package com.metroidvania.screens;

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
import com.badlogic.gdx.maps.MapObjects;
import com.badlogic.gdx.maps.tiled.TiledMap;
import com.badlogic.gdx.maps.objects.RectangleMapObject;
import com.badlogic.gdx.math.Rectangle;
import com.badlogic.gdx.utils.viewport.FitViewport;
import com.metroidvania.characters.Player;
import com.metroidvania.world.CompatibleTmxMapLoader;
import com.metroidvania.world.GameMapRenderer;
import com.metroidvania.world.MapCatalog;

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
    private static final float INTRO_DURATION = 3.05f;

    private static final String INTRO_PREFERENCE = "a01_wake_capsule_intro_seen";

    private final SpriteBatch batch;
    private TiledMap map;
    private GameMapRenderer mapRenderer;
    private final Player player;
    private final FitViewport viewport;
    private final Preferences preferences;

    private final Texture capsuleTexture;
    private final Texture terminalTexture;
    private final Texture steamTexture;
    private final TextureRegion[] capsuleFrames;
    private final Animation<TextureRegion> terminalAnimation;
    private final Animation<TextureRegion> steamAnimation;

    private float introTime = 0f;
    private float animationTime = 0f;
    private float transitionCooldown = 0f;
    private float mapWidth;
    private float mapHeight;
    private boolean waitingForMovementRelease;
    private int[] worldLayers = new int[0];
    private int[] foregroundLayers = new int[0];
    private String mapPath = "maps/Zone01_salle01/A01.tmx";
    private boolean introActive;

    public GameScreen() {
        batch = new SpriteBatch();
        map = new CompatibleTmxMapLoader().load(mapPath);
        mapRenderer = new GameMapRenderer(map);
        updateMapDimensions();
        updateLayerGroups();

        preferences = Gdx.app.getPreferences("ORPHEUS");
        introActive = !preferences.getBoolean(INTRO_PREFERENCE, false);
        player = new Player(introActive ? PLAYER_START_X : PLAYER_EXIT_X, GROUND_HEIGHT);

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
        if (layer != null) layer.setVisible(visible);
    }

    @Override
    public void render(float delta) {
        float safeDelta = Math.min(delta, 1f / 30f);
        animationTime += safeDelta;

        if (introActive) {
            introTime += safeDelta;
            if (introTime < PLAYER_EXIT_START_TIME) {
                player.updateIntroIdle(safeDelta);
            } else if (player.walkOut(safeDelta, PLAYER_EXIT_X)) {
                introActive = false;
                preferences.putBoolean(INTRO_PREFERENCE, true).flush();
            }
        } else {
            if (waitingForMovementRelease) {
                player.updateIntroIdle(safeDelta);
                if (!player.hasHorizontalInput()) waitingForMovementRelease = false;
            } else {
                player.update(safeDelta, mapWidth);
            }
            transitionCooldown = Math.max(0f, transitionCooldown - safeDelta);
            collectOverlappingItems();
            activateNearbyTerminals();
            if (transitionCooldown == 0f) enterOverlappingTransition();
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

        if (worldLayers.length > 0) mapRenderer.render(worldLayers);

        batch.begin();
        if (isA01Map()) {
            drawCapsule();
            drawAnimatedProps();
        }
        if (!introActive || introTime >= 1.35f) player.render(batch);
        batch.end();

        if (foregroundLayers.length > 0) mapRenderer.render(foregroundLayers);
    }

    private void drawCapsule() {
        int frame;
        if (!introActive) frame = 3;
        else if (introTime < 0.80f) frame = 0;
        else if (introTime < 1.10f) frame = 1;
        else if (introTime < 1.40f) frame = 2;
        else frame = 3;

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
            if (!"collect_security_key_a".equals(action) || preferences.getBoolean("securityKeyA", false)) return;
            if (overlapsPlayer(object)) {
                preferences.putBoolean("securityKeyA", true).flush();
                Gdx.app.log("GameScreen", "Security key A collected.");
            }
        });
    }

    private void activateNearbyTerminals() {
        if (!Gdx.input.isKeyJustPressed(Input.Keys.E)) return;
        forEachMapObject(object -> {
            if (!"activate_elevator_network".equals(MapCatalog.property(object, "action"))) return;
            if (!overlapsPlayer(object, 96f) || !preferences.getBoolean("securityKeyA", false)) return;
            preferences.putBoolean("elevator_power", true).flush();
            Gdx.app.log("GameScreen", "Elevator network activated.");
        });
    }

    private void enterOverlappingTransition() {
        final MapObject[] selected = {null};
        forEachMapObject(object -> {
            if (selected[0] != null || object.getName() == null || !object.getName().startsWith("Exit")) return;
            if (MapCatalog.property(object, "destination") == null || !overlapsPlayer(object)) return;
            String requirement = MapCatalog.property(object, "requires");
            if ("elevator_power".equals(requirement) && !preferences.getBoolean("elevator_power", false)) return;
            if ("securityKeyA".equals(requirement) && !preferences.getBoolean("securityKeyA", false)) return;
            selected[0] = object;
        });
        if (selected[0] == null) return;

        MapObject transition = selected[0];
        String handoff = MapCatalog.property(transition, "handoff");
        String destination = MapCatalog.property(transition, "destination");
        String connector = MapCatalog.property(transition, "connector_map");
        String arrivalAnchor = MapCatalog.property(transition, "arrival_anchor");
        String destinationPath;

        if ("corridor_map".equals(handoff)) {
            if (connector == null || connector.isBlank()) connector = MapCatalog.property(transition, "connector_id");
            destinationPath = MapCatalog.connectorPath(connector);
        } else if ("room_map".equals(handoff)) {
            String roomMap = MapCatalog.property(transition, "room_map");
            destinationPath = roomMap == null ? null : (roomMap.startsWith("maps/") ? roomMap : "maps/" + roomMap);
        } else if ("elevator_station_transfer".equals(handoff)) {
            if (connector == null || connector.isBlank()) connector = MapCatalog.property(transition, "connector_id");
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

        // Determine the anchor X in LibGDX coordinates (same as spawn[0]).
        float anchorXLibGDX = spawn[0];

        // Determine the anchor's maximum allowed Y in LibGDX (floor must be at or below this).
        // Compute from anchor's support_y_px or rectangle bottom in Tiled, converted to LibGDX.
        float anchorMaxYLibGDX = computeAnchorMaxYLibGDX(nextMap, anchorId, spawn[1]);

        // Query the Collision layer directly to find the actual floor surface at the anchor X,
        // constrained to surfaces at or below the anchor's expected ground level.
        float floorYLibGDX = findFloorAtX(nextMap, anchorXLibGDX, anchorMaxYLibGDX);

        // Fallback: if no floor found, use anchor bottom conversion with NEXT map's height.
        float anchorBottomTiled = spawn[1];
        for (int i = 0; i < nextMap.getLayers().size(); i++) {
            MapObjects objects = nextMap.getLayers().get(i).getObjects();
            for (MapObject object : objects) {
                String objAnchorId = MapCatalog.property(object, "anchor_id");
                if (anchorId.equals(objAnchorId) || anchorId.equals(object.getName())) {
                    String supportY = MapCatalog.property(object, "support_y_px");
                    if (supportY != null) {
                        anchorBottomTiled = Float.parseFloat(supportY);
                    } else if (object instanceof RectangleMapObject) {
                        Rectangle rect = ((RectangleMapObject) object).getRectangle();
                        anchorBottomTiled = rect.y + rect.height;
                    }
                    break;
                }
            }
        }
        // Use nextMap's height for fallback conversion (not the old map's height).
        int nextTilesHigh = nextMap.getProperties().get("height", Integer.class);
        int nextTileHeight = nextMap.getProperties().get("tileheight", Integer.class);
        float nextMapHeightPx = nextTilesHigh * nextTileHeight;
        float fallbackY = nextMapHeightPx - anchorBottomTiled;

        // Use collision-detected floor if available, otherwise fallback.
        float spawnY = (floorYLibGDX >= 0f) ? floorYLibGDX : fallbackY;
        float spawnX = Math.max(0f, Math.min(mapWidth - PLAYER_SIZE, anchorXLibGDX));

        mapRenderer.dispose();
        map.dispose();
        map = nextMap;
        mapPath = nextMapPath;
        mapRenderer = new GameMapRenderer(map);
        setLayerVisible("IntroSequence", false);
        setLayerVisible("AnimatedProps", false);
        updateMapDimensions();
        updateLayerGroups();
        player.setMapPosition(spawnX, spawnY);
        introActive = false;
        waitingForMovementRelease = true;
        transitionCooldown = 0.35f;
        Gdx.app.log("GameScreen", "Entered " + nextMapPath + " at " + anchorId + " (spawnX=" + spawnX + ", spawnY=" + spawnY + ", floorYLibGDX=" + floorYLibGDX + ", fallbackY=" + fallbackY + ", anchorMaxYLibGDX=" + anchorMaxYLibGDX + ")");
    }

    /**
     * Computes the anchor's maximum allowed Y in LibGDX coordinates (floor must be at or below this).
     * Uses the anchor's support_y_px property or rectangle bottom in Tiled, converted to LibGDX.
     */
    private float computeAnchorMaxYLibGDX(TiledMap map, String anchorId, float defaultTiledY) {
        float anchorBottomTiled = defaultTiledY;
        for (int i = 0; i < map.getLayers().size(); i++) {
            MapObjects objects = map.getLayers().get(i).getObjects();
            for (MapObject object : objects) {
                String objAnchorId = MapCatalog.property(object, "anchor_id");
                if (anchorId.equals(objAnchorId) || anchorId.equals(object.getName())) {
                    String supportY = MapCatalog.property(object, "support_y_px");
                    if (supportY != null) {
                        anchorBottomTiled = Float.parseFloat(supportY);
                    } else if (object instanceof RectangleMapObject) {
                        Rectangle rect = ((RectangleMapObject) object).getRectangle();
                        anchorBottomTiled = rect.y + rect.height;
                    }
                    break;
                }
            }
        }
        int tilesHigh = map.getProperties().get("height", Integer.class);
        int tileHeight = map.getProperties().get("tileheight", Integer.class);
        float mapHeightPx = tilesHigh * tileHeight;
        // Convert anchor bottom from Tiled (Y down) to LibGDX (Y up)
        return mapHeightPx - anchorBottomTiled;
    }

    /**
     * Finds the highest solid surface (floor top) at the given X coordinate that is
     * at or below the specified maxYLibGDX, by parsing the Collision layer directly.
     * Returns the LibGDX Y coordinate of the floor top, or -1 if no floor found.
     */
    private float findFloorAtX(TiledMap map, float x, float maxYLibGDX) {
        MapLayer collisionLayer = map.getLayers().get("Collision");
        if (collisionLayer == null) return -1f;

        int tilesHigh = map.getProperties().get("height", Integer.class);
        int tileHeight = map.getProperties().get("tileheight", Integer.class);
        float mapHeightPx = tilesHigh * tileHeight;

        float bestFloorTop = -1f;
        float queryHalfWidth = PLAYER_SIZE * 0.25f; // Narrow query around center

        for (MapObject object : collisionLayer.getObjects()) {
            if (!(object instanceof RectangleMapObject)) continue;
            Rectangle rect = ((RectangleMapObject) object).getRectangle();

            // Check horizontal overlap with query zone
            float objLeft = rect.x;
            float objRight = rect.x + rect.width;
            float queryLeft = x - queryHalfWidth;
            float queryRight = x + queryHalfWidth;

            if (objRight <= queryLeft || objLeft >= queryRight) continue; // No horizontal overlap

            // Convert to LibGDX coordinates (same as CollisionManager.loadCollisions)
            float libgdxTop = mapHeightPx - rect.y;
            float libgdxBottom = mapHeightPx - rect.y - rect.height;

            // Only consider surfaces whose TOP is at or below the anchor's max allowed Y.
            // This prevents selecting platforms above the anchor (e.g., Platform_1_ledge at Y=80
            // when anchor's support_y_px=192 → LibGDX maxY=32).
            if (libgdxTop <= maxYLibGDX && libgdxTop > bestFloorTop) {
                bestFloorTop = libgdxTop;
            }
        }

        return bestFloorTop;
    }

    private void forEachMapObject(java.util.function.Consumer<MapObject> consumer) {
        for (int i = 0; i < map.getLayers().size(); i++) {
            MapLayer layer = map.getLayers().get(i);
            for (int j = 0; j < layer.getObjects().getCount(); j++) consumer.accept(layer.getObjects().get(j));
        }
    }

    private boolean overlapsPlayer(MapObject object) {
        return overlapsPlayer(object, 0f);
    }

    private boolean overlapsPlayer(MapObject object, float margin) {
        if (!(object instanceof RectangleMapObject rectangleObject)) return false;
        // Convert player bounds from LibGDX (Y up) to Tiled (Y down) for comparison with TMX objects.
        float playerTiledY = mapHeight - player.getPosition().y - PLAYER_SIZE;
        Rectangle playerBoundsTiled = new Rectangle(player.getPosition().x, playerTiledY, PLAYER_SIZE, PLAYER_SIZE);
        Rectangle target = rectangleObject.getRectangle(); // Already in Tiled coordinates
        return playerBoundsTiled.overlaps(new Rectangle(target.x - margin, target.y - margin,
                target.width + margin * 2f, target.height + margin * 2f));
    }

    public boolean isPlayerDead() {
        return player.isDead();
    }

    @Override
    public void resize(int width, int height) {
        viewport.update(width, height, true);
    }

    @Override
    public void dispose() {
        player.dispose();
        capsuleTexture.dispose();
        terminalTexture.dispose();
        steamTexture.dispose();
        mapRenderer.dispose();
        map.dispose();
        batch.dispose();
    }
}