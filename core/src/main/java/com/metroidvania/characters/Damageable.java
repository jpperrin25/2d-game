package com.metroidvania.characters;

/**
 * Contrat pour toute entité pouvant recevoir des dégâts et mourir.
 * <p>
 * Implémenté par {@link Player} et {@link Enemy}, qui délèguent à une
 * instance de {@link Health}.
 */
public interface Damageable {

    /**
     * Applique des dégâts à l'entité.
     *
     * @param amount montant des dégâts
     */
    void takeDamage(int amount);

    /**
     * @return true si l'entité est morte
     */
    boolean isDead();
}
