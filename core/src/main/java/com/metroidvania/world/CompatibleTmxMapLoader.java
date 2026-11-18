package com.metroidvania.world;

import com.badlogic.gdx.files.FileHandle;
import com.badlogic.gdx.graphics.g2d.TextureRegion;
import com.badlogic.gdx.maps.ImageResolver;
import com.badlogic.gdx.maps.tiled.TiledMapTileSet;
import com.badlogic.gdx.maps.tiled.TmxMapLoader;
import com.badlogic.gdx.utils.Array;
import com.badlogic.gdx.utils.XmlReader.Element;

/**
 * TmxMapLoader resolves image-collection tiles relative to the TMX file, even
 * when the collection is declared in an external TSX. Keep those paths relative
 * to the TSX, as Tiled writes them and as the dependency loader resolves them.
 */
public final class CompatibleTmxMapLoader extends TmxMapLoader {
    private FileHandle activeTilesetFile;

    @Override
    public TiledMapTileSet loadTileSet(Element tilesetElement, FileHandle mapFile, ImageResolver imageResolver) {
        FileHandle previousTilesetFile = activeTilesetFile;
        String tilesetSource = tilesetElement.getAttribute("source", null);
        activeTilesetFile = tilesetSource == null ? mapFile : getRelativeFileHandle(mapFile, tilesetSource);
        try {
            return super.loadTileSet(tilesetElement, mapFile, imageResolver);
        } finally {
            activeTilesetFile = previousTilesetFile;
        }
    }

    @Override
    protected void addStaticTiles(FileHandle mapFile, ImageResolver imageResolver, TiledMapTileSet tileSet,
                                  Element tilesetElement, Array<Element> tileElements, String name, int firstGid,
                                  int tileWidth, int tileHeight, int spacing, int margin, int offsetX, int offsetY,
                                  String imageSource, int imageWidth, int imageHeight, FileHandle image) {
        // Atlas paths are already resolved by TmxMapLoader. Individual tile
        // images need the TSX file as their path base.
        FileHandle pathBase = image == null && activeTilesetFile != null ? activeTilesetFile : mapFile;
        super.addStaticTiles(pathBase, imageResolver, tileSet, tilesetElement, tileElements, name, firstGid,
                tileWidth, tileHeight, spacing, margin, offsetX, offsetY, imageSource, imageWidth, imageHeight, image);
    }
}
