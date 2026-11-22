package com.metroidvania.ui;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.ScreenAdapter;
import com.badlogic.gdx.graphics.GL20;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.scenes.scene2d.Stage;
import com.badlogic.gdx.utils.viewport.FitViewport;

/**
 * Classe de base pour tous les écrans UI.
 * <p>
 * Fournit un Stage Scene2D, une Viewport FitViewport (512x320, cohérent avec
 * GameScreen), et un FontManager partagé.
 * <p>
 * Le Stage est construit avec son propre SpriteBatch interne (créé par LibGDX
 * lorsqu'aucun batch n'est fourni au constructeur). Aucun SpriteBatch
 * supplémentaire n'est créé : cela évite une double allocation inutile.
 * <p>
 * Les écrans héritent de cette classe pour :
 * - Accéder à la Stage et aux acteurs
 * - Gérer les inputs clavier/souris
 * - Libérer proprement les ressources via dispose()
 * <p>
 * Les textures possédées par un écran doivent être chargées via
 * {@link #loadSprite(String)} / {@link #loadBackground(String)} puis libérées
 * via {@link #disposeTexture(Texture)} dans la méthode dispose() de l'écran.
 */
public abstract class BaseScreen extends ScreenAdapter {

    protected static final float VIEW_WIDTH = 512f;
    protected static final float VIEW_HEIGHT = 320f;

    protected Stage stage;
    protected FitViewport viewport;
    protected FontManager fontManager;

    public BaseScreen() {
        this.fontManager = new FontManager();
    }

    @Override
    public void show() {
        viewport = new FitViewport(VIEW_WIDTH, VIEW_HEIGHT);
        viewport.apply();

        stage = new Stage(viewport);
        Gdx.input.setInputProcessor(stage);

        setupActors();
    }

    /**
     * Méthode à implémenter par les sous-classes pour créer les acteurs UI.
     * Appelée dans show() une fois la Stage initialisée.
     */
    protected abstract void setupActors();

    @Override
    public void render(float delta) {
        Gdx.gl.glClearColor(0.025f, 0.045f, 0.075f, 1f);
        Gdx.gl.glClear(GL20.GL_COLOR_BUFFER_BIT);

        stage.act(delta);
        stage.draw();
    }

    @Override
    public void resize(int width, int height) {
        viewport.update(width, height, true);
    }

    @Override
    public void hide() {
    }

    @Override
    public void dispose() {
        if (stage != null) {
            stage.dispose();
        }
        if (fontManager != null) {
            fontManager.dispose();
        }
    }

    /**
     * Charge une texture d'opaque (fond) avec mipmaps. Les fonds NÉRÉIDE-7 sont
     * en 2048x1280 et affichés dans un monde 512x320 (réduction 4x) : les
     * mipmaps évitent l'aliasing du minification sans introduire de halo (pas de
     * canal alpha sur ces fonds).
     */
    protected Texture loadBackground(String path) {
        Texture texture = new Texture(Gdx.files.internal(path), true);
        texture.setFilter(
            Texture.TextureFilter.MipMapLinearLinear,
            Texture.TextureFilter.Linear
        );
        return texture;
    }

    /**
     * Charge une texture avec canal alpha (boutons, personnages, logo).
     * Pas de mipmaps : les textures alpha downscalées développeraient des halos
     * de "alpha bleeding" (pixels transparents noirs qui déteignent sur les
     * bords). Le filtrage linéaire conserve des bords nets sans halo.
     */
    protected Texture loadSprite(String path) {
        Texture texture = new Texture(Gdx.files.internal(path));
        texture.setFilter(
            Texture.TextureFilter.Linear,
            Texture.TextureFilter.Linear
        );
        return texture;
    }

    /**
     * Libère une texture possédée par l'écran, en ignorant les références nulles.
     */
    protected static void disposeTexture(Texture texture) {
        if (texture != null) {
            texture.dispose();
        }
    }
}