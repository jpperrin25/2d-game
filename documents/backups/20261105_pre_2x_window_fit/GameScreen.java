package com.metroidvania.screens;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.ScreenAdapter;
import com.badlogic.gdx.graphics.GL20;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.graphics.glutils.ShapeRenderer;
import com.metroidvania.characters.Player;

public class GameScreen extends ScreenAdapter {

    private static final float WORLD_WIDTH = 640f;
    private static final float GROUND_HEIGHT = 32f;

    private final SpriteBatch batch;
    private final ShapeRenderer shapeRenderer;
    private final Player player;

    public GameScreen() {
        batch = new SpriteBatch();
        shapeRenderer = new ShapeRenderer();
        player = new Player(100f, GROUND_HEIGHT);
    }

    @Override
    public void render(float delta) {
        float safeDelta = Math.min(delta, 1f / 30f);

        Gdx.gl.glClearColor(0.055f, 0.075f, 0.085f, 1f);
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT);

        player.update(safeDelta, WORLD_WIDTH);

        shapeRenderer.begin(ShapeRenderer.ShapeType.Filled);
        shapeRenderer.setColor(0.18f, 0.24f, 0.23f, 1f);
        shapeRenderer.rect(0f, 0f, WORLD_WIDTH, GROUND_HEIGHT);
        shapeRenderer.end();

        batch.begin();
        player.render(batch);
        batch.end();
    }

    @Override
    public void dispose() {
        player.dispose();
        batch.dispose();
        shapeRenderer.dispose();
    }
}
