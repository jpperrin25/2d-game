package com.metroidvania;

import com.badlogic.gdx.Game;
import com.metroidvania.screens.GameScreen;

public class MetroidvaniaGame extends Game {

    @Override
    public void create() {
        setScreen(new GameScreen());
    }
}
