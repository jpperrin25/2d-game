package com.metroidvania.screens;

import com.badlogic.gdx.graphics.Color;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.TextureRegion;
import com.badlogic.gdx.scenes.scene2d.Actor;
import com.badlogic.gdx.scenes.scene2d.ui.Image;
import com.badlogic.gdx.scenes.scene2d.ui.Label;
import com.badlogic.gdx.scenes.scene2d.ui.TextButton;
import com.badlogic.gdx.scenes.scene2d.utils.ChangeListener;
import com.badlogic.gdx.scenes.scene2d.utils.TextureRegionDrawable;
import com.badlogic.gdx.utils.Align;
import com.metroidvania.ui.BaseScreen;

/**
 * Écran Game Over ORPHEUS / NÉRÉIDE-7.
 * <p>
 * Composition (monde logique 512x320, FitViewport) :
 * - Fond Game Over NÉRÉIDE-7 plein écran (16:10, aucune déformation).
 * - Explorateur au sol en bas à gauche, proportions conservées.
 * - Titre "SIGNAL PERDU" (rouge, forte présence) en haut, centré.
 * - Sous-titre "CONNEXION AVEC L'EXPLORATEUR INTERROMPUE" sous le titre.
 * - Boutons RECOMMENCER (primaire) et RETOUR AU MENU (secondaire), centrés.
 * <p>
 * Les textes sont rendus dynamiquement par LibGDX. Chaque bouton utilise ses
 * trois états (normal / survol / pressé).
 */
public class GameOverScreen extends BaseScreen {

    private static final String BG_PATH =
        "sprites/ui/screens/game_over/backgrounds/gameover_background_v001.png";
    private static final String POSE_PATH =
        "sprites/ui/screens/game_over/characters/player_gameover_pose_v001.png";
    private static final String BTN_RESTART =
        "sprites/ui/screens/game_over/buttons/btn_restart_%s.png";
    private static final String BTN_MENU =
        "sprites/ui/screens/game_over/buttons/btn_main_menu_%s.png";

    private static final String TITLE_TEXT = "SIGNAL PERDU";
    private static final String SUBTITLE_TEXT = "CONNEXION AVEC L'EXPLORATEUR INTERROMPUE";
    private static final String RESTART_TEXT = "RECOMMENCER";
    private static final String MENU_TEXT = "RETOUR AU MENU";

    private static final float MARGIN = 16f;
    private static final float BUTTON_WIDTH = 200f;
    private static final float TITLE_FONT_SIZE = 36f;
    private static final float SUBTITLE_FONT_SIZE = 14f;
    private static final float BUTTON_FONT_SIZE = 16f;

    private final Runnable onRestart;
    private final Runnable onMainMenu;

    private Texture backgroundTexture;
    private Texture poseTexture;
    private Texture restartNormal;
    private Texture restartHover;
    private Texture restartPressed;
    private Texture menuNormal;
    private Texture menuHover;
    private Texture menuPressed;

    public GameOverScreen(Runnable onRestart, Runnable onMainMenu) {
        this.onRestart = onRestart;
        this.onMainMenu = onMainMenu;
    }

    @Override
    protected void setupActors() {
        // 1. Fond plein ecran.
        backgroundTexture = loadBackground(BG_PATH);
        Image background = new Image(wrap(backgroundTexture));
        background.setSize(VIEW_WIDTH, VIEW_HEIGHT);
        background.setPosition(0f, 0f);
        stage.addActor(background);

        // 2. Explorateur au sol, bas gauche, proportions conservees (1171x367).
        poseTexture = loadSprite(POSE_PATH);
        float poseWidth = 150f;
        float poseHeight = poseWidth / ratio(poseTexture);
        Image pose = new Image(wrap(poseTexture));
        pose.setSize(poseWidth, poseHeight);
        pose.setPosition(MARGIN, MARGIN);
        stage.addActor(pose);

        // 3. Titre + sous-titre, en haut, centres (setSize fixe la zone d'alignement).
        Label title = new Label(TITLE_TEXT,
            new Label.LabelStyle(fontManager.getFont(TITLE_FONT_SIZE), Color.RED));
        title.setSize(VIEW_WIDTH, TITLE_FONT_SIZE);
        title.setAlignment(Align.center);
        title.setPosition(0f, VIEW_HEIGHT - TITLE_FONT_SIZE - 22f);
        stage.addActor(title);

        Label subtitle = new Label(SUBTITLE_TEXT,
            new Label.LabelStyle(fontManager.getFont(SUBTITLE_FONT_SIZE), new Color(0.85f, 0.92f, 1f, 1f)));
        subtitle.setSize(VIEW_WIDTH, SUBTITLE_FONT_SIZE);
        subtitle.setAlignment(Align.center);
        subtitle.setPosition(0f, title.getY() - SUBTITLE_FONT_SIZE - 12f);
        stage.addActor(subtitle);

        // 4. Boutons (3 etats), centres.
        restartNormal = loadSprite(String.format(BTN_RESTART, "normal"));
        restartHover = loadSprite(String.format(BTN_RESTART, "hover"));
        restartPressed = loadSprite(String.format(BTN_RESTART, "pressed"));
        menuNormal = loadSprite(String.format(BTN_MENU, "normal"));
        menuHover = loadSprite(String.format(BTN_MENU, "hover"));
        menuPressed = loadSprite(String.format(BTN_MENU, "pressed"));

        float buttonHeight = BUTTON_WIDTH / ratio(restartNormal);
        float buttonX = (VIEW_WIDTH - BUTTON_WIDTH) / 2f;

        TextButton restartButton = createButton(
            RESTART_TEXT, restartNormal, restartHover, restartPressed, Color.WHITE);
        restartButton.setSize(BUTTON_WIDTH, buttonHeight);
        restartButton.setPosition(buttonX, subtitle.getY() - 18f - buttonHeight);
        restartButton.addListener(new ChangeListener() {
            @Override
            public void changed(ChangeEvent event, Actor actor) {
                onRestart.run();
            }
        });
        stage.addActor(restartButton);

        TextButton menuButton = createButton(
            MENU_TEXT, menuNormal, menuHover, menuPressed, new Color(0.82f, 0.88f, 0.98f, 1f));
        menuButton.setSize(BUTTON_WIDTH, buttonHeight);
        menuButton.setPosition(buttonX, restartButton.getY() - buttonHeight - 12f);
        menuButton.addListener(new ChangeListener() {
            @Override
            public void changed(ChangeEvent event, Actor actor) {
                onMainMenu.run();
            }
        });
        stage.addActor(menuButton);
    }

    private TextButton createButton(String label, Texture normal, Texture hover, Texture pressed,
                                    Color fontColor) {
        TextButton.TextButtonStyle style = new TextButton.TextButtonStyle();
        style.up = wrap(normal);
        style.over = wrap(hover);
        style.down = wrap(pressed);
        style.checked = style.down;
        style.font = fontManager.getFont(BUTTON_FONT_SIZE);
        style.fontColor = new Color(fontColor);
        style.overFontColor = new Color(Color.WHITE);
        style.downFontColor = new Color(0.72f, 0.82f, 1f, 1f);
        style.checkedFontColor = new Color(0.72f, 0.82f, 1f, 1f);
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
        disposeTexture(restartNormal);
        disposeTexture(restartHover);
        disposeTexture(restartPressed);
        disposeTexture(menuNormal);
        disposeTexture(menuHover);
        disposeTexture(menuPressed);
        super.dispose();
    }
}