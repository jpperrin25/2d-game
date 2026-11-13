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

    public CollisionManager(TiledMap map) {

        setMap(map);

    }

    public void loadCollisions() {

        solidRectangles.clear();

        if (collisionLayer == null) {
            return;
        }

        for (MapObject object: collisionLayer.getObjects()) {

            if (object instanceof RectangleMapObject rectangleMapObject) {

                Rectangle rectangle = rectangleMapObject.getRectangle();

                solidRectangles.add(rectangle);

            }

        }
    }

    public void setMap(TiledMap map) {

        collisionLayer = map.getLayers().get("Collision");

        loadCollisions();
    }

    public boolean hasCollision(Rectangle entityBounds) {

        for (Rectangle rectangle : solidRectangles) {

            if (rectangle.overlaps(entityBounds)) {
                return true;

            }
        }

        return false;

    }
}
