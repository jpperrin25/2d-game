package com.metroidvania.characters;

/**
 * Gère les points de vie et l'invulnérabilité temporaire d'un personnage.
 * <p>
 * Classe pure Java, sans dépendance LibGDX, sans dépendance à
 * {@link Player} ou {@link Enemy}, immédiatement testable unitairement.
 */
public class Health {

    private final int maxHealth;
    private int currentHealth;
    private float invulnerableTimer;

    /**
     * Crée une santé avec le maximum donné.
     *
     * @param maxHealth points de vie maximum, doit être strictement positif
     * @throws IllegalArgumentException si {@code maxHealth <= 0}
     */
    public Health(int maxHealth) {
        if (maxHealth <= 0) {
            throw new IllegalArgumentException("maxHealth doit être strictement positif");
        }
        this.maxHealth = maxHealth;
        this.currentHealth = maxHealth;
        this.invulnerableTimer = 0f;
    }

    /**
     * @return les points de vie actuels, toujours compris entre 0 et maxHealth
     */
    public int getCurrentHealth() {
        return currentHealth;
    }

    /**
     * @return les points de vie maximum
     */
    public int getMaxHealth() {
        return maxHealth;
    }

    /**
     * @return true si les points de vie actuels sont inférieurs ou égaux à 0
     */
    public boolean isDead() {
        return currentHealth <= 0;
    }

    /**
     * @return true si l'invulnérabilité est actuellement active
     */
    public boolean isInvulnerable() {
        return invulnerableTimer > 0f;
    }

    /**
     * Applique des dégâts au personnage.
     * <p>
     * Les dégâts nuls ou négatifs sont ignorés. Un personnage mort
     * ne peut pas recevoir de dégâts. L'invulnérabilité bloque
     * les dégâts pendant sa durée. La vie est bornée à 0 minimum.
     *
     * @param amount montant des dégâts à appliquer
     */
    public void takeDamage(int amount) {
        if (amount <= 0) {
            return;
        }
        if (isDead()) {
            return;
        }
        if (isInvulnerable()) {
            return;
        }
        currentHealth = Math.max(0, currentHealth - amount);
    }

    /**
     * Soigne le personnage.
     * <p>
     * Les soins nuls ou négatifs sont ignorés. Une entité morte ne peut
     * pas être soignée. La vie est bornée à maxHealth maximum.
     *
     * @param amount montant des soins à appliquer
     */
    public void heal(int amount) {
        if (amount <= 0) {
            return;
        }
        if (isDead()) {
            return;
        }
        currentHealth = Math.min(maxHealth, currentHealth + amount);
    }

    /**
     * Active l'invulnérabilité pour une durée donnée.
     * <p>
     * Une durée nulle ou négative est ignorée.
     *
     * @param durationSeconds durée d'invulnérabilité en secondes
     */
    public void setInvulnerable(float durationSeconds) {
        if (durationSeconds > 0f) {
            invulnerableTimer = durationSeconds;
        }
    }

    /**
     * Fait évoluer le timer d'invulnérabilité.
     * Doit être appelée régulièrement (cycle de mise à jour).
     *
     * @param delta temps écoulé depuis le dernier appel, en secondes
     */
    public void update(float delta) {
        if (invulnerableTimer > 0f) {
            invulnerableTimer = Math.max(0f, invulnerableTimer - delta);
        }
    }
}
