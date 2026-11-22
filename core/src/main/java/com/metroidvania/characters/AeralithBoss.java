package com.metroidvania.characters;

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.Animation;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.graphics.g2d.TextureRegion;
import com.badlogic.gdx.math.Vector2;
import com.metroidvania.animation.BossState;

public class AeralithBoss extends Enemy {

    private static final float WIDTH = 128f;
    private static final float HEIGHT = 128f;

    private final Texture[] hoverTextures;
    private final Animation<TextureRegion> hoverAnimation;

    private float animationTime = 0f;
    private static final float PATROL_LEFT = 280f;
    private static final float PATROL_RIGHT = 520f;
    private static final float MOVE_SPEED = 65f;

    private float direction = -1f;
    private static final float HOVER_DURATION = 3f;
    private static final float PREPARE_DURATION = 0.8f;
    private static final float DIVE_SPEED = 300f;
    private static final float VULNERABLE_DURATION = 2f;
    private static final float RETURN_SPEED = 180f;

    private static final float HOVER_Y = 120f;
    private static final float DIVE_Y = 60f;

    private BossState state = BossState.HOVER_IDLE;
    private float stateTimer = 0f;
    private boolean preparingDive = false;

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
            state = BossState.DEATH;
            return;
        }

        animationTime += delta;
        stateTimer += delta;

        switch (state) {

            case HOVER_IDLE:

                if (!preparingDive) {

                    position.x += direction * MOVE_SPEED * delta;

                    if (position.x <= PATROL_LEFT) {
                        position.x = PATROL_LEFT;
                        direction = 1f;
                    } else if (position.x >= PATROL_RIGHT) {
                        position.x = PATROL_RIGHT;
                        direction = -1f;
                    }

                    if (stateTimer >= HOVER_DURATION) {
                        preparingDive = true;
                        stateTimer = 0f;
                    }

                } else if (stateTimer >= PREPARE_DURATION) {

                    state = BossState.DIVE_ATTACK;
                    stateTimer = 0f;
                    preparingDive = false;
                }

                break;

            case DIVE_ATTACK:

                position.y -= DIVE_SPEED * delta;

                if (position.y <= DIVE_Y) {
                    position.y = DIVE_Y;
                    state = BossState.STAGGER_VULNERABLE;
                    stateTimer = 0f;
                }

                break;

            case STAGGER_VULNERABLE:

                if (stateTimer >= VULNERABLE_DURATION) {
                    state = BossState.FLIGHT_REPOSITION;
                    stateTimer = 0f;
                }

                break;

            case FLIGHT_REPOSITION:

                position.y += RETURN_SPEED * delta;

                if (position.y >= HOVER_Y) {
                    position.y = HOVER_Y;
                    state = BossState.HOVER_IDLE;
                    stateTimer = 0f;
                }

                break;

            case WING_SWEEP:
            case DEATH:
                break;
        }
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