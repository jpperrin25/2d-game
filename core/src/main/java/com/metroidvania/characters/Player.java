package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;
import com.metroidvania.input.PlayerController;

public class Player extends Entity {
    
    private float speed = 150f;

    public Player(Vector2 position, float width, float height) {

        super(position, width, height);
    }

    @Override 
    public void update(float delta) {

        position.x += velocity.x * delta;
        position.y += velocity.y * delta;
}

public void setDirection(float direction) {
        velocity.x = direction * speed;
    }
}
