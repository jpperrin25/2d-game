package com.metroidvania.physics;

import com.badlogic.gdx.math.Rectangle;

/**
 * Null implementation of CollisionManager for testing.
 * Returns no collisions, allowing free movement.
 */
public class NullCollisionManager extends CollisionManager {

    public NullCollisionManager() {
        super(null);
    }

    @Override
    public Rectangle getHorizontalCollision(Rectangle entityBounds, float nextX) {
        return null; // No horizontal collisions
    }

    @Override
    public Rectangle getVerticalCollision(Rectangle entityBounds, float nextY) {
        return null; // No vertical collisions
    }

    @Override
    public void setMap(com.badlogic.gdx.maps.tiled.TiledMap map) {
        // No-op
    }
}