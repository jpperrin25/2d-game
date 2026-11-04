package com.metroidvania;

import com.badlogic.gdx.Game;
import com.metroidvania.screens.GameScreen;


public class MetroidvaniaGame extends Game {
    

    @Override
    public void create() {
        setScreen(new GameScreen());
    }

    @Override
    public void render() {
         super.render();
    }

    @Override
    public void dispose() {
       super.dispose();
    }
}
