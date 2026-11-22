package com.metroidvania.input;

import com.metroidvania.characters.Player;

/**
 * Test implementation of PlayerController that doesn't require LibGDX initialization.
 * Allows programmatic control of player input for testing.
 */
public class TestPlayerController extends PlayerController {

    private float horizontalDirection = 0f;
    private boolean running = false;
    private boolean jumpPressed = false;

    public TestPlayerController() {
        super((Player) null);
    }

    public void setHorizontalDirection(float direction) {
        this.horizontalDirection = Math.max(-1f, Math.min(1f, direction));
    }

    public void setRunning(boolean running) {
        this.running = running;
    }

    public void setJumpPressed(boolean jumpPressed) {
        this.jumpPressed = jumpPressed;
    }

    @Override
    public float getHorizontalDirection() {
        return horizontalDirection;
    }

    @Override
    public boolean isRunning() {
        return running;
    }

    @Override
    public boolean isJumpJustPressed() {
        boolean result = jumpPressed;
        jumpPressed = false; // Consume the jump press
        return result;
    }

    public void resetJump() {
        jumpPressed = false;
    }
}