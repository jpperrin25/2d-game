package com.metroidvania.input;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.Input;
import com.metroidvania.characters.Player;

public class PlayerController {

    private Player player;

    public PlayerController(Player player) {

        this.player = player;
    }

    public void update() {

        player.setRunning(Gdx.input.isKeyPressed(Input.Keys.SHIFT_LEFT));
        
        if (Gdx.input.isKeyPressed(Input.Keys.RIGHT)) {
            player.setDirection(1); // Droite
        } else if (Gdx.input.isKeyPressed(Input.Keys.LEFT)) {
            player.setDirection(-1); // Gauche
        } else {
            player.setDirection(0); // Arrêt
        }

        if (Gdx.input.isKeyJustPressed(Input.Keys.SPACE)) {

            player.jump();  // Appeler la méthode jump() du joueur

        }

    }
}
