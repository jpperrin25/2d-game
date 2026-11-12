package com.metroidvania.physics;

import com.badlogic.gdx.maps.MapLayer;
import com.badlogic.gdx.maps.MapObject;
import com.badlogic.gdx.maps.objects.RectangleMapObject;
import com.badlogic.gdx.maps.tiled.TiledMap;
import com.badlogic.gdx.math.Rectangle;

import java.util.ArrayList;

import com.badlogic.gdx.Gdx;

public class CollisionManager {

    private TiledMap map;
    private MapLayer collisionLayer;
    private ArrayList<Rectangle> solidRectangles = new ArrayList<>();

    public CollisionManager(TiledMap map) {

        this.map =  map;
        collisionLayer = map.getLayers().get("Collision");

    }

    public void loadCollisions() {

        for (MapObject object: collisionLayer.getObjects()) {

            if (object instanceof RectangleMapObject rectangleMapObject) {

                Rectangle rectangle = rectangleMapObject.getRectangle();

                solidRectangles.add(rectangle);

                Gdx.app.log("CollisionManager", "Coordonné Y : " + rectangle.y);

            }

        }
    }
}
