package com.metroidvania.combat;

import com.badlogic.gdx.math.Vector2;
import com.badlogic.gdx.math.Rectangle;
import com.metroidvania.characters.Entity;

public class Projectile extends Entity {

    private static final float SPEED = 450f;
    private static final float SIZE = 8f;

    private final int damage = 1;
    private boolean active = true;

    public Projectile(Vector2 position, int direction) {
        super(position, SIZE, SIZE);

        velocity.x = direction * SPEED;
    }

    @Override public void update(float delta) {
        if (!active) {
            return;
        }

        float nextX = position.x + velocity.x * delta;

        Rectangle bounds = getBounds();

        if (collisionManager != null && collisionManager.getHorizontalCollision(bounds, nextX) != null) {
            active = false;
            return;
        }

        position.x = nextX;
    }

    public Rectangle getBounds() {
        return new Rectangle(position.x, position.y, width, height);
    }

    public int getDamage() {
        return damage;
    }

    public boolean isActive() {
        return active;
    }

    public void deactivate() {
        active = false;
    }
    
}
