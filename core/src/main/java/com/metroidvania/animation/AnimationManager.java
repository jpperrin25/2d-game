package com.metroidvania.animation;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.Animation;
import com.badlogic.gdx.graphics.g2d.Sprite;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.graphics.g2d.TextureRegion;

import java.util.ArrayList;
import java.util.EnumMap;
import java.util.List;
import java.util.Map;

public class AnimationManager {

    private final Map<PlayerState, Animation<TextureRegion>> animations = new EnumMap<>(PlayerState.class);

    private final List<Texture> textures = new ArrayList<>();
    private final Sprite sprite = new Sprite();

    private PlayerState currentState = PlayerState.IDLE;
    private float stateTime = 0f;

    public AnimationManager() {
        loadAnimation(PlayerState.IDLE, "idle", "player_idle_", 6, 0.18f, true);
        loadAnimation(PlayerState.WALK, "walk", "player_walk_", 8, 0.10f, true);
        loadAnimation(PlayerState.RUN, "run", "player_run_", 7, 0.075f, true);
        loadAnimation(PlayerState.JUMP, "jump", "player_jump_", 7, 0.10f, false);
        loadAnimation(PlayerState.FALL, "fall", "player_fall_", 5, 0.10f, false);
        loadAnimation(PlayerState.SHOOT, "shoot", "player_shoot_", 8, 0.10f, false);
        loadAnimation(PlayerState.SHOOT_MOVING, "shoot_while_moving", "player_shoot_while_moving_", 6, 0.10f, true);
        loadAnimation(PlayerState.CROUCH, "crouch", "player_crouch_", 5, 0.10f, false);
    }

    private void loadAnimation(
            PlayerState state,
            String folder,
            String prefix,
            int frameCount,
            float frameDuration,
            boolean looping) {
        TextureRegion[] frames = new TextureRegion[frameCount];

        for (int i = 0; i < frameCount; i++) {
            String filename = String.format("%s%02d.png", prefix, i + 1);
            String path = "sprites/player/normal/" + folder + "/" + filename;

            Texture texture = new Texture(Gdx.files.internal(path));
            texture.setFilter(Texture.TextureFilter.Nearest, Texture.TextureFilter.Nearest);

            textures.add(texture);
            frames[i] = new TextureRegion(texture);
        }

        Animation<TextureRegion> animation = new Animation<>(frameDuration, frames);

        animation.setPlayMode(
                looping ? Animation.PlayMode.LOOP : Animation.PlayMode.NORMAL);

        animations.put(state, animation);
    }

    public void setState(PlayerState newState) {
        if (newState != currentState) {
            currentState = newState;
            stateTime = 0f;
        }
    }

    public void restartAnimation() {
    stateTime = 0f;
    }

    public void update(float delta) {
        stateTime += delta;
    }

    public void render(
            SpriteBatch batch,
            float x,
            float y,
            float width,
            float height,
            boolean facingLeft) {
        Animation<TextureRegion> animation = animations.get(currentState);
        TextureRegion frame = animation.getKeyFrame(stateTime);

        sprite.setRegion(frame);
        sprite.setFlip(facingLeft, false);
        if (currentState == PlayerState.CROUCH) {
            float scale = 0.75f;

            float scaledWidth = width * scale;
            float scaledHeight = height * scale;

            float offsetX = (width - scaledWidth) / 2f;

            sprite.setBounds(
                    x + offsetX,
                    y,
                    scaledWidth,
                    scaledHeight);
        } else {
            sprite.setBounds(x, y, width, height);
        }

        sprite.draw(batch);
        
    }

    public void dispose() {
        for (Texture texture : textures) {
            texture.dispose();
        }
        textures.clear();
    }
}
