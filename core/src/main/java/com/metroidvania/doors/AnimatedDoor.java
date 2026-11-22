package com.metroidvania.doors;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.Animation;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.graphics.g2d.TextureRegion;

public class AnimatedDoor {

    private static final int FRAME_COUNT = 6;
    private static final float FRAME_DURATION = 0.10f;

    private final Texture[] textures;
    private final Animation<TextureRegion> animation;

    private float animationTime = 0f;

    public AnimatedDoor() {
        this("sprites/doors/a01/a01_door_overlay_");
    }

    public AnimatedDoor(String texturePrefix) {

        textures = new Texture[FRAME_COUNT];
        TextureRegion[] frames = new TextureRegion[FRAME_COUNT];

        for (int i = 0; i < FRAME_COUNT; i++) {

            String path = texturePrefix
                    + String.format("%02d", i + 1) + ".png";

            textures[i] = new Texture(Gdx.files.internal(path));

            textures[i].setFilter(
                    Texture.TextureFilter.Nearest,
                    Texture.TextureFilter.Nearest);

            frames[i] = new TextureRegion(textures[i]);
        }

        animation = new Animation<>(FRAME_DURATION, frames);
        animation.setPlayMode(Animation.PlayMode.NORMAL);
    }

    public void update(float delta, boolean playerNearby) {

        if (playerNearby) {
            animationTime = Math.min(
                    animation.getAnimationDuration(),
                    animationTime + delta);
        } else {
            animationTime = Math.max(0f, animationTime - delta);
        }
    }

    public void render(
            SpriteBatch batch,
            float x,
            float y,
            float width,
            float height) {

        TextureRegion frame = animation.getKeyFrame(animationTime);

        batch.draw(frame, x, y, width, height);
    }

    public boolean isOpen() {
        return animation.isAnimationFinished(animationTime);
    }

    public void dispose() {

        for (Texture texture : textures) {
            texture.dispose();
        }
    }
}