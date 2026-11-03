package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;

public abstract class Entity {

    protected final Vector2 position = new Vector2();
    protected final Vector2 velocity = new Vector2();

    public Vector2 getPosition() {
        return position;
    }

    public Vector2 getVelocity() {
        return velocity;
    }
}
