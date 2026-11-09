package com.metroidvania.characters;

import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.metroidvania.animation.AnimationManager;
import com.metroidvania.animation.PlayerState;
import com.metroidvania.input.PlayerController;

public class Player extends Entity {

    private static final float WIDTH = 64f;
    private static final float HEIGHT = 64f;

    private static final float WALK_SPEED = 150f;
    private static final float RUN_SPEED = 260f;
    private static final float JUMP_SPEED = 430f;
    private static final float GRAVITY = 1100f;

    private final PlayerController controller;
    private final AnimationManager animationManager;

    private float groundY;

    private boolean grounded = true;
    private boolean facingLeft = false;

    public Player(float startX, float groundY) {
        this.controller = new PlayerController();
        this.animationManager = new AnimationManager();
        this.groundY = groundY;

        position.set(startX, groundY);
    }

    public void update(float delta, float worldWidth) {
        float direction = controller.getHorizontalDirection();

        float speed = controller.isRunning() ? RUN_SPEED : WALK_SPEED;
        velocity.x = direction * speed;

        if (direction < 0f) {
            facingLeft = true;
        } else if (direction > 0f) {
            facingLeft = false;
        }

        if (grounded && controller.isJumpJustPressed()) {
            velocity.y = JUMP_SPEED;
            grounded = false;
        }

        if (!grounded) {
            velocity.y -= GRAVITY * delta;
        }

        position.mulAdd(velocity, delta);

        if (position.x < 0f) {
            position.x = 0f;
        }

        if (position.x > worldWidth - WIDTH) {
            position.x = worldWidth - WIDTH;
        }

        if (position.y <= groundY) {
            position.y = groundY;
            velocity.y = 0f;
            grounded = true;
        }

        updateAnimationState(direction);
        animationManager.update(delta);
    }

    public void updateIntroIdle(float delta) {
        velocity.set(0f, 0f);
        animationManager.setState(PlayerState.IDLE);
        animationManager.update(delta);
    }

    public boolean hasHorizontalInput() {
        return controller.getHorizontalDirection() != 0f;
    }

    /** Resets the player at an incoming Tiled anchor when loading another map. */
    public void setMapPosition(float x, float y) {
        groundY = y;
        position.set(x, y);
        velocity.set(0f, 0f);
        grounded = true;
    }

    /** Walks the existing player sprite out of the capsule during the opening scene. */
    public boolean walkOut(float delta, float targetX) {
        float remaining = targetX - position.x;
        if (remaining <= 0.5f) {
            position.x = targetX;
            velocity.x = 0f;
            animationManager.setState(PlayerState.IDLE);
            animationManager.update(delta);
            return true;
        }

        float step = Math.min(WALK_SPEED * delta, remaining);
        position.x += step;
        velocity.x = step / Math.max(delta, 0.0001f);
        facingLeft = false;
        animationManager.setState(PlayerState.WALK);
        animationManager.update(delta);
        return position.x >= targetX;
    }

    private void updateAnimationState(float direction) {
        if (!grounded) {
            animationManager.setState(velocity.y > 0f ? PlayerState.JUMP : PlayerState.FALL);
        } else if (direction == 0f) {
            animationManager.setState(PlayerState.IDLE);
        } else if (controller.isRunning()) {
            animationManager.setState(PlayerState.RUN);
        } else {
            animationManager.setState(PlayerState.WALK);
        }
    }

    public void render(SpriteBatch batch) {
        animationManager.render(
            batch,
            position.x,
            position.y,
            WIDTH,
            HEIGHT,
            facingLeft
        );
    }

    public void dispose() {
        animationManager.dispose();
    }
}
