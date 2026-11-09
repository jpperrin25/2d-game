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
import com.badlogic.gdx.maps.MapLayer;
import com.badlogic.gdx.maps.tiled.TiledMap;
import com.badlogic.gdx.maps.tiled.renderers.OrthogonalTiledMapRenderer;
import com.badlogic.gdx.utils.viewport.FitViewport;
import com.metroidvania.characters.Player;
import com.metroidvania.world.CompatibleTmxMapLoader;

public class GameScreen extends ScreenAdapter {

    private static final float VIEW_WIDTH = 512f;
    private static final float WORLD_HEIGHT = 320f;
    private static final float MAP_WIDTH = 768f;
    private static final float GROUND_HEIGHT = 32f;

    private static final float CAPSULE_X = 96f;
    private static final float CAPSULE_WIDTH = 96f;
    private static final float CAPSULE_HEIGHT = 128f;
    private static final float PLAYER_START_X = 112f;
    private static final float PLAYER_EXIT_X = 224f;
    private static final float PLAYER_EXIT_START_TIME = 2.30f;
    private static final float INTRO_DURATION = 3.05f;

    private static final String INTRO_PREFERENCE = "a01_wake_capsule_intro_seen";

    private final SpriteBatch batch;
    private final TiledMap map;
    private final OrthogonalTiledMapRenderer mapRenderer;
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
    private boolean introActive;

    public GameScreen() {
        batch = new SpriteBatch();
        map = new CompatibleTmxMapLoader().load("maps/Zone01_salle01/A01.tmx");
        mapRenderer = new OrthogonalTiledMapRenderer(map, 1f);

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
            player.update(safeDelta, MAP_WIDTH);
        }

        viewport.apply();
        OrthographicCamera camera = (OrthographicCamera) viewport.getCamera();
        float halfView = VIEW_WIDTH / 2f;
        float playerCenterX = player.getPosition().x + 32f;
        camera.position.x = Math.max(halfView, Math.min(MAP_WIDTH - halfView, playerCenterX));
        camera.position.y = WORLD_HEIGHT / 2f;
        camera.update();

        batch.setProjectionMatrix(camera.combined);
        mapRenderer.setView(camera);

        Gdx.gl.glClearColor(0.025f, 0.045f, 0.075f, 1f);
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT);

        int[] worldLayers = layerIndexes(false);
        int[] foregroundLayers = layerIndexes(true);
        if (worldLayers.length > 0) mapRenderer.render(worldLayers);

        batch.begin();
        drawCapsule();
        drawAnimatedProps();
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

    private int[] layerIndexes(boolean foreground) {
        java.util.ArrayList<Integer> indexes = new java.util.ArrayList<>();
        for (int i = 0; i < map.getLayers().size(); i++) {
            MapLayer layer = map.getLayers().get(i);
            boolean isForeground = layer.getName() != null && layer.getName().startsWith("Foreground");
            if (isForeground == foreground) indexes.add(i);
        }
        return indexes.stream().mapToInt(Integer::intValue).toArray();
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
