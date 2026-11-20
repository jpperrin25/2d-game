package com.metroidvania.input;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.Input;
import com.metroidvania.characters.Player;
import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.Input;

/** Reads keyboard controls and can also drive a player through update(). */
public class PlayerController {
    private final Player player;

    public PlayerController() {
        this.player = null;
    }

    public PlayerController(Player player) {
        this.player = player;
    }

    public float getHorizontalDirection() {
        boolean left = Gdx.input.isKeyPressed(Input.Keys.Q) || Gdx.input.isKeyPressed(Input.Keys.LEFT);
        boolean right = Gdx.input.isKeyPressed(Input.Keys.D) || Gdx.input.isKeyPressed(Input.Keys.RIGHT);
        if (left == right)
            return 0f;
        return right ? 1f : -1f;
    }

    public boolean isRunning() {
        return Gdx.input.isKeyPressed(Input.Keys.SHIFT_LEFT);
    }

    public boolean isJumpJustPressed() {
        return Gdx.input.isKeyJustPressed(Input.Keys.SPACE) || Gdx.input.isKeyJustPressed(Input.Keys.Z);
    }

    /**
     * Compatibility entry point for callers that construct a controller with a
     * player.
     */
    public void update() {
        if (player == null)
            return;
        player.setRunning(isRunning());
        player.setDirection(getHorizontalDirection());
        if (isJumpJustPressed())
            player.jump();
    }

    public boolean isCrouching() {
        return Gdx.input.isKeyPressed(Input.Keys.DOWN);
    }
}
