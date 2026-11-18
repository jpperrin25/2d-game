package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;
import com.metroidvania.physics.CollisionManager;

/** Shared position and velocity state for playable and enemy entities. */
public abstract class Entity {
    protected final Vector2 position = new Vector2();
    protected final Vector2 velocity = new Vector2();
    protected float width;
    protected float height;
    protected CollisionManager collisionManager;

    protected Entity(Vector2 initialPosition, float width, float height) {
        position.set(initialPosition);
        this.width = width;
        this.height = height;
    }

    public abstract void update(float delta);

    public Vector2 getPosition() {
        return position;
    }

    public Vector2 getVelocity() {
        return velocity;
    }

    public float getWidth() {
        return width;
    }

    public float getHeight() {
        return height;
    }

    public void setCollisionManager(CollisionManager collisionManager){

        this.collisionManager = collisionManager;
    }
}
