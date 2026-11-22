package com.metroidvania.characters;

import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.math.Vector2;
import com.metroidvania.animation.AnimationManager;
import com.metroidvania.animation.PlayerState;
import com.metroidvania.input.PlayerController;
import com.badlogic.gdx.math.Rectangle;

public class Player extends Entity {
    private static final float WIDTH = 64f;
    private static final float HEIGHT = 64f;
    private static final float WALK_SPEED = 150f;
    private static final float RUN_SPEED = 260f;
    private static final float JUMP_SPEED = 430f;
    private static final float GRAVITY = 1100f;

    private final PlayerController controller;
    private final AnimationManager animationManager;
    private final Health health;
    private static final float INVULNERABILITY_DURATION = 1f;
    private float invulnerabilityTimer = 0f;
    private boolean grounded = false;
    private boolean doubleJumpUnlocked = false;
    private int jumpsUsed = 0;
    private static final int MAX_JUMPS = 2;
    private boolean facingLeft;
    private boolean crouching;
    private static final float SHOOT_ANIMATION_DURATION = 0.8f;
    private float shootAnimationTimer = 0f;
    private boolean manualDirectionSet;
    private boolean manualRunningSet;
    private boolean manualJumpRequested;
    private float manualDirection;
    private boolean manualRunning;

    public Player(float startX, float startY) {
        super(new Vector2(startX, startY), WIDTH, HEIGHT);
        this.controller = new PlayerController();
        this.animationManager = new AnimationManager();
        this.health = new Health(100);

    }

    @Override
    public void update(float delta) {
        update(delta, Float.MAX_VALUE);
    }

    public void update(float delta, float worldWidth) {

        invulnerabilityTimer = Math.max(0f, invulnerabilityTimer - delta);
        crouching = controller.isCrouching();

        float direction = manualDirectionSet ? manualDirection : controller.getHorizontalDirection();
        boolean running = manualRunningSet ? manualRunning : controller.isRunning();

        if (isDead()) {
            velocity.set(0f, 0f);
            animationManager.setState(PlayerState.IDLE);
            animationManager.update(delta);
            return;
        }

        // Empêcher le déplacement horizontal si le joueur est accroupi
        if (crouching) {
            direction = 0f;
        }

        velocity.x = direction * (running ? RUN_SPEED : WALK_SPEED);

        if (direction < 0f)
            facingLeft = true;
        else if (direction > 0f)
            facingLeft = false;

        boolean jumpPressed = manualJumpRequested || controller.isJumpJustPressed();
        manualJumpRequested = false;

        if (jumpPressed) {

            if (grounded) {

                // Premier saut depuis le sol
                velocity.y = JUMP_SPEED;
                grounded = false;
                jumpsUsed = 1;

            } else if (doubleJumpUnlocked && jumpsUsed < MAX_JUMPS) {

                // Deuxième saut en l'air
                velocity.y = JUMP_SPEED;
                jumpsUsed++;
            }
        }

        velocity.y -= GRAVITY * delta;

        float nextX = position.x + velocity.x * delta;
        Rectangle currentBounds = new Rectangle(position.x, position.y, WIDTH, HEIGHT);
        Rectangle obstacle = collisionManager.getHorizontalCollision(currentBounds, nextX);

        if (obstacle == null) {
            position.x = nextX;
        } else {
            if (velocity.x > 0) {
                position.x = obstacle.x - WIDTH;
            } else if (velocity.x < 0) {
                position.x = obstacle.x + obstacle.width;
            }
        }

        float nextY = position.y + velocity.y * delta;

        currentBounds.setPosition(position.x, position.y);

        Rectangle verticalObstacle = collisionManager.getVerticalCollision(currentBounds, nextY);
        grounded = false;

        if (verticalObstacle == null) {
            position.y = nextY;
        } else {
            if (velocity.y < 0) {
                position.y = verticalObstacle.y + verticalObstacle.height;
                velocity.y = 0f;
                grounded = true;
                jumpsUsed = 0;
            } else if (velocity.y > 0) {
                position.y = verticalObstacle.y - HEIGHT;
                velocity.y = 0f;
            }
        }

        if (position.x < 0f)
            position.x = 0f;

        if (position.x > worldWidth - WIDTH)
            position.x = Math.max(0f, worldWidth - WIDTH);

        shootAnimationTimer = Math.max(0f, shootAnimationTimer - delta);
        updateAnimationState(direction, running);
        animationManager.update(delta);
    }

    public void updateIntroIdle(float delta) {
        velocity.set(0f, 0f);
        animationManager.setState(PlayerState.IDLE);
        animationManager.update(delta);
    }

    public boolean hasHorizontalInput() {
        return (manualDirectionSet && manualDirection != 0f) || controller.getHorizontalDirection() != 0f;
    }

    /** Resets the player at an incoming Tiled anchor when loading another map. */
    public void setMapPosition(float x, float y) {
        position.set(x, y);
        velocity.set(0f, 0f);
        grounded = false;
        manualDirectionSet = false;
        manualJumpRequested = false;
        jumpsUsed = 0;
    }

    /**
     * Walks the existing player sprite out of the capsule during the opening scene.
     */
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

    /** Controls retained for the entity-driven input API. */
    public void setRunning(boolean running) {
        manualRunning = running;
        manualRunningSet = true;
    }

    public void setDirection(float direction) {
        manualDirection = Math.max(-1f, Math.min(1f, direction));
        manualDirectionSet = true;
    }

    public void jump() {
        if (isDead()) {
            return;
        }

        manualJumpRequested = true;
    }

    private void updateAnimationState(float direction, boolean running) {

        if (!grounded) {
            animationManager.setState(
                    velocity.y > 0f ? PlayerState.JUMP : PlayerState.FALL);

        } else if (crouching) {
            animationManager.setState(PlayerState.CROUCH);

        } else if (shootAnimationTimer > 0f) {
            if (direction != 0f) {
                animationManager.setState(PlayerState.SHOOT_MOVING);
            } else {
                animationManager.setState(PlayerState.SHOOT);
            }

        } else if (direction == 0f) {
            animationManager.setState(PlayerState.IDLE);

        } else if (running) {
            animationManager.setState(PlayerState.RUN);

        } else {
            animationManager.setState(PlayerState.WALK);
        }

    }

    public void render(SpriteBatch batch) {
        animationManager.render(batch, position.x, position.y, WIDTH, HEIGHT, facingLeft);
    }

    public void takeDamage(int damage) {

        if (invulnerabilityTimer > 0f || health.isDead() || damage <= 0) {
            return;
        }

        health.takeDamage(damage);

        invulnerabilityTimer = INVULNERABILITY_DURATION;
    }

    public void heal(int amount) {
        health.heal(amount);
    }

    public boolean isDead() {
        return health.isDead();
    }

    public int getCurrentHealth() {
        return health.getCurrentHealth();
    }

    public int getMaxHealth() {
        return health.getMaxHealth();
    }

    public boolean isFacingLeft() {
        return facingLeft;
    }

    public boolean isCrouching() {
        return crouching;
    }

    public void dispose() {
        animationManager.dispose();
    }

    public void respawn(float x, float y) {

        health.reset();
        invulnerabilityTimer = INVULNERABILITY_DURATION;

        setMapPosition(x, y);

    }

    public void triggerShootAnimation() {
        if (isDead()) {
            return;
        }

        shootAnimationTimer = SHOOT_ANIMATION_DURATION;
        animationManager.restartAnimation();

    }

    public void unlockDoubleJump() {
        doubleJumpUnlocked = true;
    }

    public boolean hasDoubleJump() {
        return doubleJumpUnlocked;
    }

}
