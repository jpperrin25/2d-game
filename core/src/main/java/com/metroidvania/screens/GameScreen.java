package com.metroidvania.screens;

import com.badlogic.gdx.ScreenAdapter;
import com.metroidvania.input.PlayerController;
import com.metroidvania.characters.Player;
import com.metroidvania.characters.BasicEnemy;
import com.badlogic.gdx.math.Vector2;
import com.badlogic.gdx.graphics.glutils.ShapeRenderer;
import com.badlogic.gdx.utils.ScreenUtils;

public class GameScreen extends ScreenAdapter {

    private Player player;
    private BasicEnemy basicEnemy;
    private PlayerController playerController;
    private ShapeRenderer shapeRenderer;

    public GameScreen() {

        this.player = new Player(new Vector2(100, 100), 32f, 32f);
        this.basicEnemy = new BasicEnemy(new Vector2(300,50), 32f, 32f, 3);
        this.playerController = new PlayerController(this.player);
        this.shapeRenderer = new ShapeRenderer();
    }

    @Override
    public void render(float delta) {

        ScreenUtils.clear(0.15f, 0.15f, 0.2f, 1f);
        playerController.update();
        player.update(delta);
        basicEnemy.update(delta);
        shapeRenderer.begin(ShapeRenderer.ShapeType.Filled);

        shapeRenderer.setColor(0f, 1f, 0f, 1f);
        shapeRenderer.rect(player.getPosition().x, player.getPosition().y, player.getWidth(), player.getHeight());
        shapeRenderer.setColor(1f, 0f, 0f, 1f);
        shapeRenderer.rect(basicEnemy.getPosition().x, basicEnemy.getPosition().y, basicEnemy.getWidth(), basicEnemy.getHeight());

        shapeRenderer.end();

    }

    @Override 
    public void dispose() {
        shapeRenderer.dispose();
    }
}
