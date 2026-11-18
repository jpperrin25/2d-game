package com.metroidvania.animation;

import com.badlogic.gdx.graphics.g2d.SpriteBatch;

public class NullAnimationManager extends AnimationManager {

    public NullAnimationManager() {
        super(false);
    }

    @Override
    public void setState(PlayerState newState) {
        // No-op for testing
    }

    @Override
    public void update(float delta) {
        // No-op for testing
    }

    @Override
    public void render(SpriteBatch batch, float x, float y, float width, float height, boolean facingLeft) {
        // No-op for testing
    }

    @Override
    public void dispose() {
        // No-op for testing
    }
}