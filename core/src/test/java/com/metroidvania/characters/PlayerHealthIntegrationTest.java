package com.metroidvania.characters;

import static org.junit.jupiter.api.Assertions.*;

import com.metroidvania.animation.NullAnimationManager;
import org.junit.jupiter.api.Test;

class PlayerHealthIntegrationTest {

    @Test
    void player_implimente_damageable() {
        Player player = new Player(10f, 60f, new NullAnimationManager());
        assertInstanceOf(Damageable.class, player);
    }

    @Test
    void player_takeDamage_reduit_vie() {
        Player player = new Player(10f, 60f, new NullAnimationManager());
        assertEquals(100, player.getHealth().getCurrentHealth());
        player.takeDamage(30);
        assertEquals(70, player.getHealth().getCurrentHealth());
        assertFalse(player.isDead());
    }

    @Test
    void player_isDead_quand_vie_a_zero() {
        Player player = new Player(10f, 60f, new NullAnimationManager());
        player.takeDamage(100);
        assertTrue(player.isDead());
        assertEquals(0, player.getHealth().getCurrentHealth());
    }

    @Test
    void player_constructeur_inchange() {
        Player player = new Player(10f, 60f, new NullAnimationManager());
        assertNotNull(player.getHealth());
        assertEquals(100, player.getHealth().getMaxHealth());
    }
}
