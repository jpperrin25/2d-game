package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;

public abstract class Entity {

    protected Vector2 position;
    protected Vector2 velocity;

    protected float width;
    protected float height;

    public Entity(Vector2 position, float width, float height) {

        this.position = new Vector2(position);
        this.width = width;
        this.height = height;
        this.velocity = new Vector2(0, 0);

    }
    
    public abstract void update(float delta);

    public Vector2 getPosition() {
        
        return new Vector2(this.position);
    }

    public float getWidth() {
        return width;
    }

    public float getHeight() {
        return height;
    }
}
