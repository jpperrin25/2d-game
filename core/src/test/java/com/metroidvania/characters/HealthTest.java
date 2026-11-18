package com.metroidvania.characters;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class HealthTest {

    @Test
    void initialisation_vie_egale_max() {
        Health h = new Health(100);
        assertEquals(100, h.getCurrentHealth());
        assertEquals(100, h.getMaxHealth());
        assertFalse(h.isDead());
        assertFalse(h.isInvulnerable());
    }

    @Test
    void maxHealth_strictement_positif() {
        assertThrows(IllegalArgumentException.class, () -> new Health(0));
        assertThrows(IllegalArgumentException.class, () -> new Health(-5));
    }

    @Test
    void degats_positifs_reduisent_vie() {
        Health h = new Health(100);
        h.takeDamage(30);
        assertEquals(70, h.getCurrentHealth());
        assertFalse(h.isDead());
    }

    @Test
    void degats_nuls_ignores() {
        Health h = new Health(100);
        h.takeDamage(0);
        assertEquals(100, h.getCurrentHealth());
    }

    @Test
    void degats_negatifs_ignores() {
        Health h = new Health(100);
        h.takeDamage(-10);
        assertEquals(100, h.getCurrentHealth());
    }

    @Test
    void vie_bornee_a_zero() {
        Health h = new Health(100);
        h.takeDamage(150);
        assertEquals(0, h.getCurrentHealth());
        assertTrue(h.isDead());
    }

    @Test
    void soins_positifs_augmentent_vie() {
        Health h = new Health(100);
        h.takeDamage(40);
        h.heal(20);
        assertEquals(80, h.getCurrentHealth());
    }

    @Test
    void soins_nuls_ignores() {
        Health h = new Health(100);
        h.takeDamage(30);
        h.heal(0);
        assertEquals(70, h.getCurrentHealth());
    }

    @Test
    void soins_negatifs_ignores() {
        Health h = new Health(100);
        h.takeDamage(30);
        h.heal(-10);
        assertEquals(70, h.getCurrentHealth());
    }

    @Test
    void vie_bornee_a_max() {
        Health h = new Health(100);
        h.heal(50);
        assertEquals(100, h.getCurrentHealth());
    }

    @Test
    void entite_morte_ne_peut_pas_etre_soignee() {
        Health h = new Health(100);
        h.takeDamage(100);
        assertTrue(h.isDead());
        h.heal(50);
        assertEquals(0, h.getCurrentHealth());
    }

    @Test
    void degats_apres_mort_ignores() {
        Health h = new Health(100);
        h.takeDamage(100);
        h.takeDamage(10);
        assertEquals(0, h.getCurrentHealth());
        assertTrue(h.isDead());
    }

    @Test
    void invulnerabilite_blocke_degats() {
        Health h = new Health(100);
        h.setInvulnerable(2f);
        assertTrue(h.isInvulnerable());
        h.takeDamage(50);
        assertEquals(100, h.getCurrentHealth());
    }

    @Test
    void timer_expiration_permet_degats() {
        Health h = new Health(100);
        h.setInvulnerable(1f);
        h.update(1f);
        assertFalse(h.isInvulnerable());
        h.takeDamage(30);
        assertEquals(70, h.getCurrentHealth());
    }

    @Test
    void update_decremente_timer() {
        Health h = new Health(100);
        h.setInvulnerable(1f);
        h.update(0.3f);
        assertTrue(h.isInvulnerable());
        h.update(0.8f);
        assertFalse(h.isInvulnerable());
    }
}
