package com.metroidvania.characters;

import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.math.Vector2;
import com.metroidvania.animation.AnimationManager;
import com.metroidvania.animation.PlayerState;
import com.metroidvania.input.PlayerController;
import com.badlogic.gdx.math.Rectangle;

public class Player extends Entity implements Damageable {
    private static final float WIDTH = 64f;
    private static final float HEIGHT = 64f;
    private static final float WALK_SPEED = 150f;
    private static final float RUN_SPEED = 260f;
    private static final float JUMP_SPEED = 430f;
    private static final float GRAVITY = 1100f;

    private static final int MAX_HEALTH = 100;

    private final PlayerController controller;
    private final AnimationManager animationManager;
    private final Health health;
    private boolean grounded = true;
    private boolean facingLeft;
    private boolean manualDirectionSet;
    private boolean manualRunningSet;
    private boolean manualJumpRequested;
    private float manualDirection;
    private boolean manualRunning;
    private float groundY;

    public Player(float startX, float startY) {
        this(startX, startY, new AnimationManager());
    }

    public Player(float startX, float startY, AnimationManager animationManager) {
        super(new Vector2(startX, startY), WIDTH, HEIGHT);
        this.controller = new PlayerController();
        this.animationManager = animationManager;
        this.health = new Health(MAX_HEALTH);
        this.groundY = startY;
    }

    @Override
    public void update(float delta) {
        update(delta, Float.MAX_VALUE);
    }

    public void update(float delta, float worldWidth) {
        health.update(delta);

        float direction = manualDirectionSet ? manualDirection : controller.getHorizontalDirection();
        boolean running = manualRunningSet ? manualRunning : controller.isRunning();
        velocity.x = direction * (running ? RUN_SPEED : WALK_SPEED);

        if (direction < 0f)
            facingLeft = true;
        else if (direction > 0f)
            facingLeft = false;

        boolean jumpPressed = manualJumpRequested || controller.isJumpJustPressed();
        manualJumpRequested = false;
        if (grounded && jumpPressed) {
            velocity.y = JUMP_SPEED;
            grounded = false;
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
            } else if (velocity.y > 0) {
                    position.y = verticalObstacle.y - HEIGHT;
                    velocity.y = 0f;
                }
            }
        
        

        if(position.x < 0f)
           position.x = 0f;
    
        if(position.x > worldWidth-WIDTH)
           position.x = Math.max(0f,worldWidth-WIDTH);
    
        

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
        groundY = y;
        position.set(x, y);
        velocity.set(0f, 0f);
        grounded = true;
        manualDirectionSet = false;
        manualJumpRequested = false;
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
        manualJumpRequested = true;
    }

    @Override
    public void takeDamage(int amount) {
        health.takeDamage(amount);
    }

    @Override
    public boolean isDead() {
        return health.isDead();
    }

    /**
     * @return l'instance de santé du joueur
     */
    public Health getHealth() {
        return health;
    }

    private void updateAnimationState(float direction, boolean running) {
        if (!grounded)
            animationManager.setState(velocity.y > 0f ? PlayerState.JUMP : PlayerState.FALL);
        else if (direction == 0f)
            animationManager.setState(PlayerState.IDLE);
        else if (running)
            animationManager.setState(PlayerState.RUN);
        else
            animationManager.setState(PlayerState.WALK);
    }

    public void render(SpriteBatch batch) {
        animationManager.render(batch, position.x, position.y, WIDTH, HEIGHT, facingLeft);
    }

    public void dispose() {
        animationManager.dispose();
    }

}
