package com.metroidvania.ui;

import com.badlogic.gdx.graphics.OrthographicCamera;
import com.badlogic.gdx.graphics.g2d.BitmapFont;
import com.badlogic.gdx.graphics.glutils.ShapeRenderer;
import com.badlogic.gdx.utils.Disposable;
import com.metroidvania.characters.Player;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;

public class HUD implements Disposable {

    private final ShapeRenderer shapeRenderer;
    private final BitmapFont font;
    private final OrthographicCamera camera;
    private final SpriteBatch batch;

    public HUD() {

        shapeRenderer = new ShapeRenderer();
        font = new BitmapFont();
        batch = new SpriteBatch();

        camera = new OrthographicCamera();
        camera.setToOrtho(false, 512f, 320f);
    }

    public void render(Player player) {

        camera.update();

        float healthRatio = (float) player.getCurrentHealth() / player.getMaxHealth();

        shapeRenderer.setProjectionMatrix(camera.combined);

        shapeRenderer.begin(ShapeRenderer.ShapeType.Filled);

        // Fond de la barre de vie
        shapeRenderer.setColor(0.2f, 0.2f, 0.2f, 1f);
        shapeRenderer.rect(20f, 285f, 150f, 12f);

        // Vie restante
        shapeRenderer.setColor(0f, 0.9f, 0.4f, 1f);
        shapeRenderer.rect(20f, 285f, 150f * healthRatio, 12f);

        shapeRenderer.end();

        if (player.isDead()) {

            batch.setProjectionMatrix(camera.combined);
            batch.begin();

            font.getData().setScale(2f);

            font.draw(batch, "GAME OVER", 175f, 175f);

            font.getData().setScale(1f);

            font.draw(batch, "Press R to restart", 180f, 145f);

            batch.end();
        }

    }

    @Override
    public void dispose() {

        shapeRenderer.dispose();
        font.dispose();
        batch.dispose();
    }
}
