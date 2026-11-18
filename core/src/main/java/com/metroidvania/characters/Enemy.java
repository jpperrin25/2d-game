package com.metroidvania.characters;

import com.badlogic.gdx.math.Vector2;

/**
 * Ennemi abstrait du jeu.
 * <p>
 * La gestion des points de vie est désormais déléguée à une instance de
 * {@link Health}, rendant le système de santé réutilisable par le joueur
 * et les ennemis sans duplication de code.
 */
public abstract class Enemy extends Entity implements Damageable {

    private float speed = 150f;
    private float gravity = -1600f;
    private float jumpStrength = 540f;
    private boolean onGround;
    private int damage;
    private final Health health;

    public Enemy(Vector2 position, float width, float height, int health) {
        super(position, width, height);
        this.health = new Health(health);
    }

    @Override
    public void takeDamage(int amount) {
        health.takeDamage(amount);
    }

    @Override
    public boolean isDead() {
        return health.isDead();
    }

    /**
     * @return l'instance de santé de cet ennemi
     */
    public Health getHealth() {
        return health;
    }

    public float getSpeed() {
        return speed;
    }

    public float getGravity() {
        return gravity;
    }

    public float getJumpStrength() {
        return jumpStrength;
    }

    public boolean isOnGround() {
        return onGround;
    }

    public int getDamage() {
        return damage;
    }
}
