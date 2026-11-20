package com.metroidvania.characters;

public class Health {
    
    private final int maxHealth;
    private int currentHealth;

    public Health(int maxHealth) {

        this.maxHealth = Math.max(1, maxHealth);
        this.currentHealth = this.maxHealth;
    }

    public void takeDamage(int damage) {

        if (damage <= 0 || isDead()) {
            return;
        }

        currentHealth = Math.max(0, currentHealth - damage);
    }

    public void heal(int amount) {
        if (amount <= 0 || isDead()) {
            return;
        }

        currentHealth = Math.min(maxHealth, currentHealth + amount);
    }

    public boolean isDead() {
        return currentHealth == 0;
    }

    public int getCurrentHealth() {
        return currentHealth;
    }

    public int getMaxHealth() {
        return maxHealth;
    }

    public void reset() {
        currentHealth = maxHealth;
    }
}
