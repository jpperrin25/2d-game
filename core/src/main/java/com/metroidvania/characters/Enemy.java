package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;

public abstract class Enemy extends Entity {
    
    protected final Health health;
    

    public Enemy(Vector2 position, float width, float height, int health) {
        super(position, width, height);

        this.health = new Health(health);

    }

    public void takeDamage(int damage) {
        health.takeDamage(damage);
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

}
