package com.metroidvania.world;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.files.FileHandle;
import com.badlogic.gdx.maps.MapObject;
import com.badlogic.gdx.maps.MapObjects;
import com.badlogic.gdx.maps.objects.PointMapObject;
import com.badlogic.gdx.maps.objects.RectangleMapObject;
import com.badlogic.gdx.maps.tiled.TiledMap;
import com.badlogic.gdx.math.Rectangle;
import com.badlogic.gdx.utils.XmlReader;
import com.badlogic.gdx.utils.XmlReader.Element;

import java.util.ArrayList;
import java.util.List;

/**
 * Finds rooms, connector maps, and spawn anchors from the metadata authored in
 * Tiled.
 */
public final class MapCatalog {
    private static final String MAP_ROOT = "maps";
    private static List<FileHandle> maps;

    private MapCatalog() {
    }

    public static String roomPath(String roomId) {
        return findMap("room_id", roomId);
    }

    public static String connectorPath(String connectorId) {
        return findMap("connector_id", connectorId);
    }

    private static String findMap(String propertyName, String value) {
        if (value == null || value.isBlank())
            return null;
        for (FileHandle file : getMaps()) {
            try {
                Element root = new XmlReader().parse(file);
                Element properties = root.getChildByName("properties");
                if (properties == null)
                    continue;
                for (Element property : properties.getChildrenByName("property")) {
                    if (propertyName.equals(property.getAttribute("name", ""))
                            && value.equals(property.getAttribute("value", ""))) {
                        return file.path();
                    }
                }
            } catch (Exception exception) {
                Gdx.app.error("MapCatalog", "Could not inspect " + file.path(), exception);
            }
        }
        return null;
    }

    private static List<FileHandle> getMaps() {
        if (maps != null)
            return maps;
        maps = new ArrayList<>();
        collectMaps(Gdx.files.internal(MAP_ROOT), maps);
        return maps;
    }

    private static void collectMaps(FileHandle directory, List<FileHandle> result) {
        if (!directory.exists() || !directory.isDirectory())
            return;
        for (FileHandle child : directory.list()) {
            String name = child.name().toLowerCase();
            if (child.isDirectory()) {
                if (!name.contains("backup"))
                    collectMaps(child, result);
            } else if (name.endsWith(".tmx")) {
                result.add(child);
            }
        }
    }

    /**
     * Returns the position of a named Tiled anchor as a player bottom-left
     * position.
     */
    public static float[] findAnchor(TiledMap map, String anchorId, float playerWidth) {
        if (anchorId == null || anchorId.isBlank())
            return null;
        for (int i = 0; i < map.getLayers().size(); i++) {
            MapObjects objects = map.getLayers().get(i).getObjects();
            for (MapObject object : objects) {
                String objectAnchor = property(object, "anchor_id");
                if (!anchorId.equals(objectAnchor) && !anchorId.equals(object.getName()))
                    continue;
                if (object instanceof PointMapObject point) {
                    return new float[] { point.getPoint().x, point.getPoint().y };
                }
                if (object instanceof RectangleMapObject rectangleObject) {
                    Rectangle rectangle = rectangleObject.getRectangle();
                    if (rectangle.width == 0 && rectangle.height == 0) {
                        return new float[] { rectangle.x, rectangle.y };
                    }
                    float x = rectangle.x + (rectangle.width - playerWidth) / 2f;
                    float y = rectangle.y;
                    String facing = property(object, "facing");
                    if ("right".equalsIgnoreCase(facing))
                        x -= playerWidth;
                    else if ("left".equalsIgnoreCase(facing))
                        x += playerWidth;
                    else if ("up".equalsIgnoreCase(facing))
                        y += playerWidth;
                    else if ("down".equalsIgnoreCase(facing))
                        y -= playerWidth;
                    return new float[] { x, y };
                }
                float x = numberProperty(object, "x", 0f);
                float y = numberProperty(object, "y", 0f);
                return new float[] { x, y };
            }
        }
        return null;
    }

    /** Reads an elevator's destination anchor from its connector map contract. */
    public static String elevatorArrivalAnchor(String connectorId, String destinationRoomId) {
        String path = connectorPath(connectorId);
        if (path == null)
            return null;
        try {
            Element root = new XmlReader().parse(Gdx.files.internal(path));
            for (Element object : root.getChildrenByNameRecursively("object")) {
                Element properties = object.getChildByName("properties");
                if (properties == null)
                    continue;
                String room = null;
                String anchor = null;
                for (Element property : properties.getChildrenByName("property")) {
                    String name = property.getAttribute("name", "");
                    String value = property.getAttribute("value", "");
                    if ("room".equals(name))
                        room = value;
                    if ("arrival_anchor_in_room".equals(name))
                        anchor = value;
                }
                if (destinationRoomId.equals(room) && anchor != null && !anchor.isBlank())
                    return anchor;
            }
        } catch (Exception exception) {
            Gdx.app.error("MapCatalog", "Could not read elevator connector " + connectorId, exception);
        }
        return null;
    }

    public static String property(MapObject object, String name) {
        Object value = object.getProperties().get(name);
        return value == null ? null : value.toString();
    }

    private static float numberProperty(MapObject object, String name, float fallback) {
        Object value = object.getProperties().get(name);
        if (value instanceof Number number)
            return number.floatValue();
        return fallback;
    }
}
