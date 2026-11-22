package com.metroidvania.animation;

import com.badlogic.gdx.graphics.g2d.SpriteBatch;

/**
 * Null implementation of AnimationManager for testing.
 * Doesn't load any textures, avoiding LibGDX initialization in headless tests.
 */
public class NullAnimationManager extends AnimationManager<PlayerState> {

    public NullAnimationManager() {
        super(PlayerState.class, false);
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