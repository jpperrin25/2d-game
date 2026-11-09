package com.metroidvania.world;

import com.badlogic.gdx.graphics.g2d.TextureRegion;
import com.badlogic.gdx.maps.MapObject;
import com.badlogic.gdx.maps.tiled.TiledMap;
import com.badlogic.gdx.maps.tiled.renderers.OrthogonalTiledMapRenderer;
import com.badlogic.gdx.maps.tiled.objects.TiledMapTileMapObject;
import com.badlogic.gdx.maps.tiled.TiledMapTile;

/** Renders both tile layers and the tile sprites placed as objects in Tiled. */
public final class GameMapRenderer extends OrthogonalTiledMapRenderer {
    public GameMapRenderer(TiledMap map) {
        super(map, 1f);
    }

    @Override
    public void renderObject(MapObject object) {
        if (!(object instanceof TiledMapTileMapObject tileObject)) return;

        TiledMapTile tile = tileObject.getTile();
        TextureRegion region = tile.getTextureRegion();
        float x = tileObject.getX() + tile.getOffsetX() * unitScale;
        float y = tileObject.getY() + tile.getOffsetY() * unitScale;
        float originX = tileObject.getOriginX() * unitScale;
        float originY = tileObject.getOriginY() * unitScale;
        float width = region.getRegionWidth() * unitScale;
        float height = region.getRegionHeight() * unitScale;

        batch.draw(region, x, y, originX, originY, width, height,
                tileObject.getScaleX(), tileObject.getScaleY(), tileObject.getRotation());
    }
}
