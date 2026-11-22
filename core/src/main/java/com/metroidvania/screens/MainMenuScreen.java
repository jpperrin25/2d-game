package com.metroidvania.screens;

import com.badlogic.gdx.graphics.Color;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.TextureRegion;
import com.badlogic.gdx.scenes.scene2d.Actor;
import com.badlogic.gdx.scenes.scene2d.ui.Image;
import com.badlogic.gdx.scenes.scene2d.ui.TextButton;
import com.badlogic.gdx.scenes.scene2d.utils.ChangeListener;
import com.badlogic.gdx.scenes.scene2d.utils.TextureRegionDrawable;
import com.metroidvania.ui.BaseScreen;

/**
 * Écran de menu principal ORPHEUS / NÉRÉIDE-7.
 * <p>
 * Composition (monde logique 512x320, FitViewport) :
 * - Fond NÉRÉIDE-7 plein écran (16:10 == 512:320, aucune déformation).
 * - Explorateur debout à gauche, proportions conservées.
 * - Logo ORPHEUS en haut à droite.
 * - Boutons NOUVELLE PARTIE et QUITTER en colonne à droite, sous le logo.
 * <p>
 * Les libellés sont rendus dynamiquement par LibGDX au-dessus des textures de
 * boutons (aucun texte n'est incrusté dans les images). Chaque bouton utilise
 * ses trois états (normal / survol / pressé).
 */
public class MainMenuScreen extends BaseScreen {

    private static final String BG_PATH =
        "sprites/ui/screens/main_menu/backgrounds/menu_background_v001.png";
    private static final String POSE_PATH =
        "sprites/ui/screens/main_menu/characters/player_menu_pose_v001.png";
    private static final String LOGO_PATH =
        "sprites/ui/screens/main_menu/logo/orpheus_logo_v001.png";
    private static final String BTN_NEW_GAME =
        "sprites/ui/screens/main_menu/buttons/btn_new_game_%s.png";
    private static final String BTN_QUIT =
        "sprites/ui/screens/main_menu/buttons/btn_quit_%s.png";

    private static final float MARGIN = 20f;
    private static final float BUTTON_WIDTH = 200f;
    private static final float BUTTON_FONT_SIZE = 16f;

    private final Runnable onNewGame;
    private final Runnable onQuit;

    private Texture backgroundTexture;
    private Texture poseTexture;
    private Texture logoTexture;
    private Texture newGameNormal;
    private Texture newGameHover;
    private Texture newGamePressed;
    private Texture quitNormal;
    private Texture quitHover;
    private Texture quitPressed;

    public MainMenuScreen(Runnable onNewGame, Runnable onQuit) {
        this.onNewGame = onNewGame;
        this.onQuit = onQuit;
    }

    @Override
    protected void setupActors() {
        // 1. Fond plein écran (16:10 -> 512x320, aucune déformation).
        backgroundTexture = loadBackground(BG_PATH);
        Image background = new Image(wrap(backgroundTexture));
        background.setSize(VIEW_WIDTH, VIEW_HEIGHT);
        background.setPosition(0f, 0f);
        stage.addActor(background);

        // 2. Explorateur debout, à gauche, proportions conservées (475x717).
        poseTexture = loadSprite(POSE_PATH);
        float poseHeight = 190f;
        float poseWidth = poseHeight * ratio(poseTexture);
        Image pose = new Image(wrap(poseTexture));
        pose.setSize(poseWidth, poseHeight);
        pose.setPosition(MARGIN, (VIEW_HEIGHT - poseHeight) / 2f);
        stage.addActor(pose);

        // 3. Logo ORPHEUS, en haut à droite, proportions conservées (1086x388).
        logoTexture = loadSprite(LOGO_PATH);
        float logoWidth = 220f;
        float logoHeight = logoWidth / ratio(logoTexture);
        Image logo = new Image(wrap(logoTexture));
        logo.setSize(logoWidth, logoHeight);
        logo.setPosition(VIEW_WIDTH - logoWidth - MARGIN, VIEW_HEIGHT - logoHeight - 16f);
        stage.addActor(logo);

        // 4. Boutons (3 etats), colonne a droite sous le logo.
        newGameNormal = loadSprite(String.format(BTN_NEW_GAME, "normal"));
        newGameHover = loadSprite(String.format(BTN_NEW_GAME, "hover"));
        newGamePressed = loadSprite(String.format(BTN_NEW_GAME, "pressed"));
        quitNormal = loadSprite(String.format(BTN_QUIT, "normal"));
        quitHover = loadSprite(String.format(BTN_QUIT, "hover"));
        quitPressed = loadSprite(String.format(BTN_QUIT, "pressed"));

        float buttonHeight = BUTTON_WIDTH / ratio(newGameNormal);
        float buttonX = VIEW_WIDTH - BUTTON_WIDTH - MARGIN;
        float newGameY = logo.getY() - 16f - buttonHeight;

        TextButton newGameButton = createButton(
            "NOUVELLE PARTIE", newGameNormal, newGameHover, newGamePressed);
        newGameButton.setSize(BUTTON_WIDTH, buttonHeight);
        newGameButton.setPosition(buttonX, newGameY);
        newGameButton.addListener(new ChangeListener() {
            @Override
            public void changed(ChangeEvent event, Actor actor) {
                onNewGame.run();
            }
        });
        stage.addActor(newGameButton);

        TextButton quitButton = createButton(
            "QUITTER", quitNormal, quitHover, quitPressed);
        quitButton.setSize(BUTTON_WIDTH, buttonHeight);
        quitButton.setPosition(buttonX, newGameY - buttonHeight - 14f);
        quitButton.addListener(new ChangeListener() {
            @Override
            public void changed(ChangeEvent event, Actor actor) {
                onQuit.run();
            }
        });
        stage.addActor(quitButton);
    }

    private TextButton createButton(String label, Texture normal, Texture hover, Texture pressed) {
        TextButton.TextButtonStyle style = new TextButton.TextButtonStyle();
        style.up = wrap(normal);
        style.over = wrap(hover);
        style.down = wrap(pressed);
        style.checked = style.down;
        style.font = fontManager.getFont(BUTTON_FONT_SIZE);
        style.fontColor = new Color(Color.WHITE);
        style.overFontColor = new Color(Color.WHITE);
        style.downFontColor = new Color(0.75f, 0.85f, 1f, 1f);
        style.checkedFontColor = new Color(0.75f, 0.85f, 1f, 1f);
        style.disabledFontColor = new Color(0.5f, 0.5f, 0.5f, 1f);

        TextButton button = new TextButton(label, style);
        button.pad(0f);
        return button;
    }

    private static TextureRegionDrawable wrap(Texture texture) {
        return new TextureRegionDrawable(new TextureRegion(texture));
    }

    /** width / height d'une texture. */
    private static float ratio(Texture texture) {
        return texture.getWidth() / (float) texture.getHeight();
    }

    @Override
    public void dispose() {
        disposeTexture(backgroundTexture);
        disposeTexture(poseTexture);
        disposeTexture(logoTexture);
        disposeTexture(newGameNormal);
        disposeTexture(newGameHover);
        disposeTexture(newGamePressed);
        disposeTexture(quitNormal);
        disposeTexture(quitHover);
        disposeTexture(quitPressed);
        super.dispose();
    }
}