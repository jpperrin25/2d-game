package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;

public class Player extends Entity {

    private float speed = 150f;
    private float gravity = -1600f;
    private float jumpStrength = 540f;
    private boolean onGround;

    public Player(Vector2 position, float width, float height) {

        super(position, width, height);
    }
 
    @Override
    public void update(float delta) {

        velocity.y += gravity * delta;
        position.x += velocity.x * delta;
        position.y += velocity.y * delta;

        if (position.y <= 50) {
            position.y = 50;
            velocity.y = 0;
            onGround = true;
        }
    }

    public void setDirection(float direction) {
        velocity.x = direction * speed;
    }

    public void jump() {
        
        if (onGround) {
            velocity.y = jumpStrength;
            onGround = false;
        }
    }
}
