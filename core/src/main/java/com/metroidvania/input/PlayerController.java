package com.metroidvania.input;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.Input;

public class PlayerController {

    public float getHorizontalDirection() {
        boolean left =
            Gdx.input.isKeyPressed(Input.Keys.Q)
            || Gdx.input.isKeyPressed(Input.Keys.LEFT);

        boolean right =
            Gdx.input.isKeyPressed(Input.Keys.D)
            || Gdx.input.isKeyPressed(Input.Keys.RIGHT);

        if (left == right) {
            return 0f;
        }

        return right ? 1f : -1f;
    }

    public boolean isRunning() {
        return Gdx.input.isKeyPressed(Input.Keys.SHIFT_LEFT);
    }

    public boolean isJumpJustPressed() {
        return Gdx.input.isKeyJustPressed(Input.Keys.SPACE)
            || Gdx.input.isKeyJustPressed(Input.Keys.Z);
    }
}
