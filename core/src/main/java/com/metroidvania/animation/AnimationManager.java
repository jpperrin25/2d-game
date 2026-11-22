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

/**
 * Generic animation manager that works with any enum type for states.
 * Used by both Player (PlayerState) and Enemies (EnemyState).
 */
public class AnimationManager<E extends Enum<E>> {

    private final Map<E, Animation<TextureRegion>> animations;
    private final List<Texture> textures = new ArrayList<>();
    private final Sprite sprite = new Sprite();

    private E currentState;
    private float stateTime = 0f;

    @SuppressWarnings("unchecked")
    public AnimationManager(Class<E> stateEnum) {
        this(stateEnum, true);
    }

    @SuppressWarnings("unchecked")
    public AnimationManager(Class<E> stateEnum, boolean loadTextures) {
        this.animations = new EnumMap<>(stateEnum);
        if (loadTextures) {
            initDefaultAnimations(stateEnum);
        }
    }

    private void initDefaultAnimations(Class<E> stateEnum) {
        // Default player animations - only loaded if stateEnum is PlayerState
        try {
            // Check if this is PlayerState by looking for IDLE constant
            E idleState = Enum.valueOf(stateEnum, "IDLE");
            // If we get here, it's PlayerState-compatible
            loadDefaultPlayerAnimations(stateEnum);
        } catch (Exception e) {
            // Not PlayerState, skip default loading
        }
    }

    @SuppressWarnings("unchecked")
    private void loadDefaultPlayerAnimations(Class<E> stateEnum) {
        loadAnimation(Enum.valueOf(stateEnum, "IDLE"), "player/normal/idle", "player_idle_", 6, 0.18f, true);
        loadAnimation(Enum.valueOf(stateEnum, "WALK"), "player/normal/walk", "player_walk_", 8, 0.10f, true);
        loadAnimation(Enum.valueOf(stateEnum, "RUN"), "player/normal/run", "player_run_", 7, 0.075f, true);
        loadAnimation(Enum.valueOf(stateEnum, "JUMP"), "player/normal/jump", "player_jump_", 7, 0.10f, false);
        loadAnimation(Enum.valueOf(stateEnum, "FALL"), "player/normal/fall", "player_fall_", 5, 0.10f, false);
    }

    /**
     * Adds an animation for a given state.
     * This is used by enemies to load their own animations.
     */
    public void addAnimation(E state, String folder, String prefix, int frameCount,
                             float frameDuration, boolean looping) {
        TextureRegion[] frames = new TextureRegion[frameCount];

        for (int i = 0; i < frameCount; i++) {
            String filename = String.format("%s%02d.png", prefix, i + 1);
            String path = "sprites/" + folder + "/" + filename;

            Texture texture = new Texture(Gdx.files.internal(path));
            texture.setFilter(Texture.TextureFilter.Nearest, Texture.TextureFilter.Nearest);

            textures.add(texture);
            frames[i] = new TextureRegion(texture);
        }

        Animation<TextureRegion> animation =
                new Animation<>(frameDuration, frames);

        animation.setPlayMode(
                looping ? Animation.PlayMode.LOOP : Animation.PlayMode.NORMAL
        );

        animations.put(state, animation);

        // Set initial state if not set
        if (currentState == null) {
            currentState = state;
        }
    }

    /**
     * Load animation with full path control (for player default animations).
     */
    private void loadAnimation(E state, String folder, String prefix, int frameCount,
                               float frameDuration, boolean looping) {
        TextureRegion[] frames = new TextureRegion[frameCount];

        for (int i = 0; i < frameCount; i++) {
            String filename = String.format("%s%02d.png", prefix, i + 1);
            String path = "sprites/" + folder + "/" + filename;

            Texture texture = new Texture(Gdx.files.internal(path));
            texture.setFilter(Texture.TextureFilter.Nearest, Texture.TextureFilter.Nearest);

            textures.add(texture);
            frames[i] = new TextureRegion(texture);
        }

        Animation<TextureRegion> animation =
                new Animation<>(frameDuration, frames);

        animation.setPlayMode(
                looping ? Animation.PlayMode.LOOP : Animation.PlayMode.NORMAL
        );

        animations.put(state, animation);

        if (currentState == null) {
            currentState = state;
        }
    }

    /**
     * Adds a pre-created animation for a given state.
     * This is used by enemies that create their own Animation objects.
     */
    public void addAnimation(E state, Animation<TextureRegion> animation) {
        animations.put(state, animation);

        // Set initial state if not set
        if (currentState == null) {
            currentState = state;
        }
    }

    public void setState(E newState) {
        if (newState != currentState) {
            currentState = newState;
            stateTime = 0f;
        }
    }

    public void update(float delta) {
        stateTime += delta;
    }

    public E getCurrentState() {
        return currentState;
    }

    public float getStateTime() {
        return stateTime;
    }

    /**
     * Render using internal state management (for Player).
     */
    public void render(SpriteBatch batch, float x, float y, float width, float height,
                       boolean facingLeft) {
        if (currentState == null) return;
        Animation<TextureRegion> animation = animations.get(currentState);
        if (animation == null) return;
        TextureRegion frame = animation.getKeyFrame(stateTime);

        sprite.setRegion(frame);
        sprite.setFlip(facingLeft, false);
        sprite.setBounds(x, y, width, height);
        sprite.draw(batch);
    }

    /**
     * Render using external state management (for Enemies).
     */
    public void render(SpriteBatch batch, float x, float y, float width, float height,
                       boolean facingLeft, E state, float stateTime) {
        Animation<TextureRegion> animation = animations.get(state);
        if (animation == null) return;
        TextureRegion frame = animation.getKeyFrame(stateTime);

        sprite.setRegion(frame);
        sprite.setFlip(facingLeft, false);
        sprite.setBounds(x, y, width, height);
        sprite.draw(batch);
    }

    public void dispose() {
        for (Texture texture : textures) {
            texture.dispose();
        }
        textures.clear();
    }

    /**
     * Get animation for a specific state (used to check animation completion).
     */
    public Animation<TextureRegion> getAnimation(E state) {
        return animations.get(state);
    }
}