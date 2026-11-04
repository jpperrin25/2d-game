package com.metroidvania.screens;

import com.badlogic.gdx.ScreenAdapter;
import com.metroidvania.input.PlayerController;
import com.metroidvania.characters.Player;
import com.badlogic.gdx.math.Vector2;
import com.badlogic.gdx.graphics.glutils.ShapeRenderer;
import com.badlogic.gdx.utils.ScreenUtils;

public class GameScreen extends ScreenAdapter {

    private Player player;
    private PlayerController playerController;
    private ShapeRenderer shapeRenderer;

    public GameScreen() {

        this.player = new Player(new Vector2(100, 100), 32f, 32f);
        this.playerController = new PlayerController(this.player);
        this.shapeRenderer = new ShapeRenderer();
    }

    @Override
    public void render(float delta) {

        ScreenUtils.clear(0.15f, 0.15f, 0.2f, 1f);
        playerController.update();
        player.update(delta);
        shapeRenderer.begin(ShapeRenderer.ShapeType.Filled);

        shapeRenderer.rect(player.getPosition().x, player.getPosition().y, player.getWidth(), player.getHeight());

        shapeRenderer.end();

    }

    @Override 
    public void dispose() {
        shapeRenderer.dispose();
    }
}
