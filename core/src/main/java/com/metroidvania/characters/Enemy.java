package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;

public abstract class Enemy extends Entity {

    private float speed = 150f;
    private float gravity = -1600f;
    private float jumpStrength = 540f;
    private boolean onGround;
    private int health;
    private int damage;

    public Enemy(Vector2 position, float width, float height, int health) {
        super(position, width, height);

        this.health = health;
        velocity.x = -speed;
    }    

    public void takeDamage(int damage) {
        if (isDead() || damage <= 0) {
            return;
        }

        this.health -= damage;
        
        if (health <= 0) {
            health = 0;
        }
    }

    public boolean isDead() {
        return health == 0;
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

