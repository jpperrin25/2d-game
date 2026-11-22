package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;

public class BasicEnemy extends Enemy {

    private float speed = 150f;
    
    
    public BasicEnemy (Vector2 position, float width, float height, int health) {
        super(position, width, height, health);

        velocity.x = -speed;
    }    
    
     @Override
    public void update(float delta) {
        
        position.x += velocity.x * delta;

        if (position.x >= 400) {
            position.x = 400;
            velocity.x = -velocity.x;
        }
        else if (position.x <= 200) {
            position.x = 200;
            velocity.x = -velocity.x;
        }
    }   
}