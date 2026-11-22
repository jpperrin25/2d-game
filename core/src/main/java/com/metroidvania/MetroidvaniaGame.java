package com.metroidvania;

import com.badlogic.gdx.Game;
import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.Screen;
import com.metroidvania.screens.GameOverScreen;
import com.metroidvania.screens.GameScreen;
import com.metroidvania.screens.MainMenuScreen;

public class MetroidvaniaGame extends Game {

    private GameScreen gameScreen;

    @Override
    public void create() {
        showMainMenu();
    }

    public void showMainMenu() {
        transitionTo(new MainMenuScreen(
            () -> startNewGame(),
            () -> Gdx.app.exit()
        ));
    }

    public void startNewGame() {
        gameScreen = new GameScreen();
        transitionTo(gameScreen);
    }

    public void showGameOver() {
        transitionTo(new GameOverScreen(
            () -> startNewGame(),
            () -> showMainMenu()
        ));
    }

    /**
     * Centralized screen transition. Calls setScreen() (which triggers hide() on
     * the old screen and show()+resize() on the new one), then disposes the old
     * screen exactly once. This prevents resource leaks that Game.setScreen()
     * alone would leave, since LibGDX never calls dispose() on the previous
     * screen during a transition.
     */
    private void transitionTo(Screen newScreen) {
        Screen oldScreen = getScreen();
        setScreen(newScreen);
        if (oldScreen != null) {
            oldScreen.dispose();
        }
    }

    @Override
    public void render() {
        super.render();
        if (gameScreen != null && gameScreen.isPlayerDead()) {
            gameScreen = null;
            showGameOver();
        }
    }

    @Override
    public void dispose() {
        gameScreen = null;
        super.dispose();
    }
}