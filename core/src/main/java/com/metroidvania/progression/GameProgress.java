package com.metroidvania.progression;

/** Runtime progression flags for keyed terminals and boss-awarded abilities. */
public final class GameProgress {

    // Four map-wide key/terminal unlocks. Keys are persistent access flags.
    private boolean securityKeyA;
    private boolean elevatorsUnlocked;
    private boolean portalKeyB;
    private boolean portalsUnlocked;
    private boolean missileKeyC;
    private boolean missilesUnlocked;
    private boolean plasmaChargeKeyD;
    private boolean chargedPlasmaUnlocked;

    // Boss skill rewards remain separate from the four terminal unlocks.
    private boolean spiderDefeated;
    private boolean morphBallUnlocked;
    private boolean doubleJumpUnlocked;

    public boolean hasSecurityKeyA() { return securityKeyA; }
    public void collectSecurityKeyA() { securityKeyA = true; }
    public boolean areElevatorsUnlocked() { return elevatorsUnlocked; }
    public void unlockElevators() { elevatorsUnlocked = true; }
    public boolean activateElevatorTerminal() {
        if (!securityKeyA) return false;
        unlockElevators();
        return true;
    }

    public boolean hasPortalKeyB() { return portalKeyB; }
    public void collectPortalKeyB() { portalKeyB = true; }
    public boolean arePortalsUnlocked() { return portalsUnlocked; }
    public void unlockPortals() { portalsUnlocked = true; }
    public boolean activatePortalTerminal() {
        if (!portalKeyB) return false;
        unlockPortals();
        return true;
    }

    public boolean hasMissileKeyC() { return missileKeyC; }
    public void collectMissileKeyC() { missileKeyC = true; }
    public boolean areMissilesUnlocked() { return missilesUnlocked; }
    public void unlockMissiles() { missilesUnlocked = true; }
    /** Unlocks the missile system; ammunition is tracked separately. */
    public boolean activateMissileTerminal() {
        if (!missileKeyC) return false;
        unlockMissiles();
        return true;
    }

    public boolean hasPlasmaChargeKeyD() { return plasmaChargeKeyD; }
    public void collectPlasmaChargeKeyD() { plasmaChargeKeyD = true; }
    public boolean isChargedPlasmaUnlocked() { return chargedPlasmaUnlocked; }
    public void unlockChargedPlasma() { chargedPlasmaUnlocked = true; }
    /** Unlocks charged fire; this is not a refill or recharge station. */
    public boolean activatePlasmaChargeTerminal() {
        if (!plasmaChargeKeyD) return false;
        unlockChargedPlasma();
        return true;
    }

    public boolean wasSpiderDefeated() { return spiderDefeated; }
    /** Call from the spider boss defeat event to award the Morph Ball. */
    public void onSpiderDefeated() {
        spiderDefeated = true;
        morphBallUnlocked = true;
    }
    public boolean isMorphBallUnlocked() { return morphBallUnlocked; }
    /** Separate hook for the later double-jump skill pickup. */
    public void unlockDoubleJump() { doubleJumpUnlocked = true; }
    public boolean isDoubleJumpUnlocked() { return doubleJumpUnlocked; }
}
