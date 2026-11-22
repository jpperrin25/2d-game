package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;
import com.badlogic.gdx.math.Rectangle;
import com.badlogic.gdx.graphics.Texture;
import com.badlogic.gdx.graphics.g2d.Animation;
import com.badlogic.gdx.graphics.g2d.SpriteBatch;
import com.badlogic.gdx.graphics.g2d.TextureRegion;
import com.badlogic.gdx.Gdx;

public class BasicEnemy extends Enemy {

    private float speed = 150f;
    private float patrolLeft;
    private float patrolRight;
    private final Vector2 initialPosition;
    private float gravity = -1600f;
    private Animation<TextureRegion> moveAnimation;
    private Texture[] moveTextures;
    private float animationTime = 0f;

    public BasicEnemy(Vector2 position, float width, float height, int health) {
        super(position, width, height, health, 10);

        initialPosition = new Vector2(position);
        patrolLeft = position.x - 100f;
        patrolRight = position.x + 100f;

        velocity.x = -speed;

        moveTextures = new Texture[4];
        TextureRegion[] frames = new TextureRegion[4];

        for (int i = 0; i < 4; i++) {

            String path = "sprites/enemies/nacre_mite/move/nacre_mite_move_0"
                    + (i + 1) + ".png";

            moveTextures[i] = new Texture(Gdx.files.internal(path));

            moveTextures[i].setFilter(
                    Texture.TextureFilter.Nearest,
                    Texture.TextureFilter.Nearest);

            frames[i] = new TextureRegion(moveTextures[i]);
        }

        moveAnimation = new Animation<>(0.15f, frames);
        moveAnimation.setPlayMode(Animation.PlayMode.LOOP);
    }

    @Override
    public void update(float delta) {

        animationTime += delta;

        // Application de la gravité
        velocity.y += gravity * delta;

        // Création de la hitbox de l'ennemi
        Rectangle bounds = new Rectangle(
                position.x,
                position.y,
                width,
                height);

        // Calcul de la prochaine position horizontale
        float nextX = position.x + velocity.x * delta;

        // Détection des collisions horizontales
        Rectangle horizontalCollision = collisionManager.getHorizontalCollision(bounds, nextX);

        if (horizontalCollision != null) {

            if (velocity.x > 0) {
                position.x = horizontalCollision.x - width;
            } else if (velocity.x < 0) {
                position.x = horizontalCollision.x + horizontalCollision.width;
            }

            velocity.x = -velocity.x;

        } else {
            position.x = nextX;
        }

        // Gestion des limites de patrouille
        if (position.x >= patrolRight) {
            position.x = patrolRight;
            velocity.x = -speed;
        } else if (position.x <= patrolLeft) {
            position.x = patrolLeft;
            velocity.x = speed;
        }

        // Actualisation de la hitbox après le déplacement horizontal
        bounds.setPosition(position.x, position.y);

        // Calcul de la prochaine position verticale
        float nextY = position.y + velocity.y * delta;

        // Détection des collisions verticales
        Rectangle verticalCollision = collisionManager.getVerticalCollision(bounds, nextY);

        if (verticalCollision != null) {

            if (velocity.y < 0) {
                position.y = verticalCollision.y + verticalCollision.height;
            } else if (velocity.y > 0) {
                position.y = verticalCollision.y - height;
            }

            velocity.y = 0;

        } else {
            position.y = nextY;
        }
    }

    public void render(SpriteBatch batch) {

        TextureRegion currentFrame = moveAnimation.getKeyFrame(animationTime);

        batch.draw(
                currentFrame,
                position.x,
                position.y,
                width,
                height);
    }

    public void setPatrolBounds(float left, float right) {

    patrolLeft = left;
    patrolRight = right;

    }

    public void reset() {

        resetHealth();

        position.set(initialPosition);

        velocity.set(-speed, 0f);

        animationTime = 0f;
    }

    public void dispose() {

        for (Texture texture : moveTextures) {
            texture.dispose();
        }
    }
}
