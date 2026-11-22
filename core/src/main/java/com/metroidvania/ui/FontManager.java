package com.metroidvania.ui;

import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.BitmapFont;
import com.badlogic.gdx.utils.ObjectMap;

/**
 * Gestionnaire de polices pour les écrans UI.
 * <p>
 * Crée et cache les polices BitmapFont utilisées par les menus.
 * <p>
 * Le projet ne fournit aucun fichier de police (.ttf/.fnt). La police
 * intégrée de LibGDX ( BitmapFont par défaut, hauteur de ligne ~15 px) est donc
 * réutilisée et mise à l'échelle vers la taille demandée. Le filtrage linéaire
 * est appliqué pour que les tailles agrandies (titres) restent lisibles et
 * cohérentes avec les fonds haute résolution.
 */
public class FontManager {

    /** Hauteur de ligne native de la police intégrée LibGDX (lsans-15). */
    private static final float BASE_FONT_SIZE = 15f;

    private static final float DEFAULT_FONT_SIZE = 20f;
    private static final float TITLE_FONT_SIZE = 36f;

    private final ObjectMap<String, BitmapFont> fontCache = new ObjectMap<>();

    /**
     * Retourne une police de taille standard pour le texte des boutons.
     */
    public BitmapFont getFont() {
        return getFont(DEFAULT_FONT_SIZE);
    }

    /**
     * Retourne une police de taille titrée pour les titres d'écran.
     */
    public BitmapFont getTitleFont() {
        return getFont(TITLE_FONT_SIZE);
    }

    /**
     * Retourne une police de taille personnalisée.
     * <p>
     * La police intégrée (~15 px) est mise à l'échelle vers {@code size} pixels.
     * Chaque taille distincte possède sa propre instance (texture) libérée dans
     * {@link #dispose()}.
     */
    public BitmapFont getFont(float size) {
        String key = "font_" + size;
        BitmapFont font = fontCache.get(key);
        if (font == null) {
            font = new BitmapFont();
            font.getData().setScale(size / BASE_FONT_SIZE);
            font.getRegion().getTexture().setFilter(
                Texture.TextureFilter.Linear,
                Texture.TextureFilter.Linear
            );
            fontCache.put(key, font);
        }
        return font;
    }

    /**
     * Libère toutes les polices en cache.
     */
    public void dispose() {
        for (BitmapFont font : fontCache.values()) {
            font.dispose();
        }
        fontCache.clear();
    }
}