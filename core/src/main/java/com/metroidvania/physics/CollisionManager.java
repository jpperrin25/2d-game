package com.metroidvania.physics;

import com.badlogic.gdx.maps.MapLayer;
import com.badlogic.gdx.maps.MapObject;
import com.badlogic.gdx.maps.objects.RectangleMapObject;
import com.badlogic.gdx.maps.tiled.TiledMap;
import com.badlogic.gdx.math.Rectangle;

import java.util.ArrayList;

public class CollisionManager {

    private MapLayer collisionLayer;
    private ArrayList<Rectangle> solidRectangles = new ArrayList<>();
    private float mapHeightPx = 0f;

    public CollisionManager(TiledMap map) {
        setMap(map);
    }

    public void loadCollisions(TiledMap map) {
        solidRectangles.clear();

        if (collisionLayer == null) {
            return;
        }

        int tilesHigh = map.getProperties().get("height", Integer.class);
        int tileHeight = map.getProperties().get("tileheight", Integer.class);
        mapHeightPx = tilesHigh * tileHeight;

        for (MapObject object : collisionLayer.getObjects()) {
            if (object instanceof RectangleMapObject rectangleMapObject) {
                Rectangle rectangle = rectangleMapObject.getRectangle();

                // Convert from Tiled coordinates (Y down from top) to LibGDX (Y up from bottom)
                if (mapHeightPx > 0) {
                    rectangle.y = mapHeightPx - rectangle.y - rectangle.height;
                }

                solidRectangles.add(rectangle);
            }
        }
    }

    public void setMap(TiledMap map) {
        collisionLayer = map.getLayers().get("Collision");
        loadCollisions(map);
    }

    public boolean hasCollision(Rectangle entityBounds) {
        for (Rectangle rectangle : solidRectangles) {
            if (rectangle.overlaps(entityBounds)) {
                return true;
            }
        }
        return false;
    }

    public Rectangle getHorizontalCollision(Rectangle entityBounds, float nextX) {
        float currentRight = entityBounds.x + entityBounds.width;
        float nextRight = nextX + entityBounds.width;

        for (Rectangle rectangle : solidRectangles) {
            boolean verticalOverlap = entityBounds.y < rectangle.y + rectangle.height &&
                    entityBounds.y + entityBounds.height > rectangle.y;

            if (!verticalOverlap) {
                continue;
            }

            if (nextX > entityBounds.x && currentRight <= rectangle.x && nextRight > rectangle.x) {
                return rectangle;
            }

            if (nextX < entityBounds.x && entityBounds.x >= rectangle.x + rectangle.width
                    && nextX < rectangle.x + rectangle.width) {
                return rectangle;
            }
        }
        return null;
    }

    public Rectangle getVerticalCollision(Rectangle entityBounds, float nextY) {
        float currentBottom = entityBounds.y;
        float currentTop = entityBounds.y + entityBounds.height;

        float nextBottom = nextY;
        float nextTop = nextY + entityBounds.height;

        for (Rectangle rectangle : solidRectangles) {
            boolean horizontalOverlap = 
                entityBounds.x < rectangle.x + rectangle.width &&
                entityBounds.x + entityBounds.width > rectangle.x;
            
            if (!horizontalOverlap) {
                continue;
            }    

            if (nextY < entityBounds.y && currentBottom >= rectangle.y + rectangle.height && nextBottom < rectangle.y + rectangle.height) {
                return rectangle;
            }

            if (nextY > entityBounds.y && currentTop <= rectangle.y && nextTop >= rectangle.y) {
                return rectangle;
            }
        }
        return null;
    }
}