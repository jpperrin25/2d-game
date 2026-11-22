package com.metroidvania.characters;

public interface Damageable {
    void takeDamage(int amount);
    boolean isDead();
}