package com.example.weighttrackerjustincarloflorida;

import org.junit.Test;
import static org.junit.Assert.*;

/**
 * Developer: Justin Carlo Florida
 * Course: CS-499 Computer Science Capstone (2026)
 * CS-499 NEW TESTS: Password hashing and verification.
 * CS-499 Module Seven: Final Project Submission and ePortfolio Preparation
 * CS-499 Final review: Expanded password-security edge-case testing
 * to address instructor feedback.
 */
public class PasswordSecurityTest {
    @Test public void correctPasswordMatchesAndWrongPasswordFails() {
        String encoded = PasswordSecurity.hashPassword("TestPass123!");
        assertTrue(PasswordSecurity.verifyPassword("TestPass123!", encoded));
        assertFalse(PasswordSecurity.verifyPassword("WrongPass123!", encoded));
    }

    @Test public void storedValueDoesNotContainPlaintext() {
        String encoded = PasswordSecurity.hashPassword("TestPass123!");
        assertTrue(encoded.startsWith("pbkdf2_sha256$"));
        assertFalse(encoded.contains("TestPass123!"));
    }

    @Test public void samePasswordUsesDifferentRandomSalts() {
        String first = PasswordSecurity.hashPassword("TestPass123!");
        String second = PasswordSecurity.hashPassword("TestPass123!");
        assertNotEquals(first, second);
        assertTrue(PasswordSecurity.verifyPassword("TestPass123!", first));
        assertTrue(PasswordSecurity.verifyPassword("TestPass123!", second));
    }

    @Test public void malformedHashesAreRejected() {
        assertFalse(PasswordSecurity.verifyPassword("password", "password"));
        assertFalse(PasswordSecurity.verifyPassword("password", "pbkdf2_sha256$bad$xxx$yyy"));
        assertFalse(PasswordSecurity.verifyPassword(null, null));
    }

    // Added for CS-499 final review: Reject empty or missing login credentials.
    @Test
    public void emptyAndNullPasswordsAreRejected() {
        String encoded = PasswordSecurity.hashPassword("TestPass123!");

        assertFalse(PasswordSecurity.verifyPassword("", encoded));
        assertFalse(PasswordSecurity.verifyPassword(null, encoded));
        assertFalse(PasswordSecurity.verifyPassword("TestPass123!", ""));
        assertFalse(PasswordSecurity.verifyPassword("TestPass123!", null));
    }

    // Added for CS-499 final review: Verify legacy short passwords.
    @Test
    public void legacyShortPasswordCanBeVerified() {
        String encoded = PasswordSecurity.hashPassword("abc");

        assertTrue(PasswordSecurity.verifyPassword("abc", encoded));
        assertFalse(PasswordSecurity.verifyPassword("abcd", encoded));
    }

    // Added for CS-499 final review: Reject invalid iteration counts.
    @Test
    public void invalidIterationCountsAreRejected() {
        String encoded = PasswordSecurity.hashPassword("TestPass123!");

        String tooLow = encoded.replace("$210000$", "$99999$");
        String tooHigh = encoded.replace("$210000$", "$1000001$");

        assertFalse(PasswordSecurity.verifyPassword("TestPass123!", tooLow));
        assertFalse(PasswordSecurity.verifyPassword("TestPass123!", tooHigh));
    }

    // Added for CS-499 final review: Reject invalid Base64 credential data.
    @Test
    public void invalidBase64IsRejected() {
        String malformed = "pbkdf2_sha256$210000$!!!$!!!";

        assertFalse(PasswordSecurity.verifyPassword("TestPass123!", malformed));
    }
}
