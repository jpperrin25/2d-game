package com.metroidvania.characters;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.Animation;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.graphics.g2d.TextureRegion;
import com.badlogic.gdx.math.Vector2;

public class AeralithBoss extends Enemy {

    private static final float WIDTH = 128f;
    private static final float HEIGHT = 128f;

    private final Texture[] hoverTextures;
    private final Animation<TextureRegion> hoverAnimation;

    private float animationTime = 0f;

    public AeralithBoss(Vector2 position) {
        super(position, WIDTH, HEIGHT, 100, 20);

        hoverTextures = new Texture[4];
        TextureRegion[] frames = new TextureRegion[4];

        for (int i = 0; i < 4; i++) {

            String path = "sprites/bosses/aeralith/hover_idle/aeralith_hover_idle_"
                    + String.format("%02d", i + 1) + ".png";

            hoverTextures[i] = new Texture(Gdx.files.internal(path));

            hoverTextures[i].setFilter(
                    Texture.TextureFilter.Nearest,
                    Texture.TextureFilter.Nearest);

            frames[i] = new TextureRegion(hoverTextures[i]);
        }

        hoverAnimation = new Animation<>(0.15f, frames);
        hoverAnimation.setPlayMode(Animation.PlayMode.LOOP);
    }

    @Override
    public void update(float delta) {
        if (isDead()) {
            return;
        }

        animationTime += delta;
    }

    public void render(SpriteBatch batch) {
        if (isDead()) {
            return;
        }

        TextureRegion frame = hoverAnimation.getKeyFrame(animationTime);

        batch.draw(
                frame,
                position.x,
                position.y,
                width,
                height);
    }

    public void dispose() {
        for (Texture texture : hoverTextures) {
            texture.dispose();
        }
    }
}