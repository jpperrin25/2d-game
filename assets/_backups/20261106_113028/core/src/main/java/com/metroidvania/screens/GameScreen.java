package com.metroidvania.screens;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.ScreenAdapter;
import com.badlogic.gdx.graphics.GL20;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.graphics.glutils.ShapeRenderer;
import com.badlogic.gdx.maps.MapLayer;
import com.badlogic.gdx.maps.tiled.TiledMap;
import com.badlogic.gdx.maps.tiled.renderers.OrthogonalTiledMapRenderer;
import com.badlogic.gdx.utils.viewport.FitViewport;
import com.metroidvania.characters.Player;
import com.metroidvania.world.CompatibleTmxMapLoader;

public class GameScreen extends ScreenAdapter {

    private static final float WORLD_WIDTH = 512f;
    private static final float WORLD_HEIGHT = 320f;
    private static final float GROUND_HEIGHT = 32f;

    private final SpriteBatch batch;
    private final ShapeRenderer shapeRenderer;
    private final TiledMap map;
    private final OrthogonalTiledMapRenderer mapRenderer;
    private final Player player;
    private final FitViewport viewport;

    public GameScreen() {
        batch = new SpriteBatch();
        shapeRenderer = new ShapeRenderer();
        map = new CompatibleTmxMapLoader().load("maps/Zone01_salle01/A01.tmx");
        mapRenderer = new OrthogonalTiledMapRenderer(map, 1f);
        player = new Player(80f, GROUND_HEIGHT);
        viewport = new FitViewport(WORLD_WIDTH, WORLD_HEIGHT);
        viewport.apply();
    }

    @Override
    public void render(float delta) {
        float safeDelta = Math.min(delta, 1f / 30f);

        viewport.apply();
        batch.setProjectionMatrix(viewport.getCamera().combined);
        shapeRenderer.setProjectionMatrix(viewport.getCamera().combined);
        mapRenderer.setView((com.badlogic.gdx.graphics.OrthographicCamera) viewport.getCamera());

        Gdx.gl.glClearColor(0.055f, 0.075f, 0.085f, 1f);
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT);

        player.update(safeDelta, WORLD_WIDTH);

        int[] worldLayers = layerIndexes(false);
        int[] foregroundLayers = layerIndexes(true);
        if (worldLayers.length > 0) mapRenderer.render(worldLayers);

        batch.begin();
        player.render(batch);
        batch.end();

        if (foregroundLayers.length > 0) mapRenderer.render(foregroundLayers);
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
        mapRenderer.dispose();
        map.dispose();
        batch.dispose();
        shapeRenderer.dispose();
    }
}
