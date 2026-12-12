package com.example.weighttrackerjustincarloflorida;
import org.junit.Test;
import static org.junit.Assert.*;
/**
 * Developer: Justin Carlo Florida
 * Course: CS-499 Computer Science Capstone
 * CS-499 Enhancement One (2026): New unit tests for shared input rules.
 * CS-499 Module Seven: Final Project Submission and ePortfolio Preparation
 * CS-499 Final review: Expanded boundary-value and date-validation testing.
 */
public class WeightEntryValidatorTest {
    @Test public void validWeightAccepted() { assertTrue(WeightEntryValidator.isValidWeight(180.5)); }
    @Test public void zeroNegativeAndNonFiniteRejected() {
        assertFalse(WeightEntryValidator.isValidWeight(0));
        assertFalse(WeightEntryValidator.isValidWeight(-1));
        assertFalse(WeightEntryValidator.isValidWeight(Double.NaN));
        assertFalse(WeightEntryValidator.isValidWeight(Double.POSITIVE_INFINITY));
        assertFalse(WeightEntryValidator.isValidWeight(1401));
    }
    @Test public void dateMustBeRealIsoDate() {
        assertTrue(WeightEntryValidator.isValidDate("2026-11-12"));
        assertTrue(WeightEntryValidator.isValidDate("11/12/2026"));
        assertFalse(WeightEntryValidator.isValidDate("2026-02-30"));
        assertFalse(WeightEntryValidator.isValidDate("02/30/2026"));
    }
    @Test public void changesHaveCorrectSign() {
        assertEquals(-2.5, WeightEntryValidator.changeFromPrevious(197.5,200),0.00001);
        assertEquals(2.5, WeightEntryValidator.changeFromPrevious(200,197.5),0.00001);
    }
    // Added for CS-499 final review: Verify weight boundaries.
    @Test
    public void weightBoundariesAreValidated() {
        assertTrue(WeightEntryValidator.isValidWeight(0.1));
        assertTrue(WeightEntryValidator.isValidWeight(1400));
        assertFalse(WeightEntryValidator.isValidWeight(1400.1));
    }

    // Added for CS-499 final review: Verify leap years and missing dates.
    @Test
    public void leapYearsAndMissingDatesAreValidated() {
        assertTrue(WeightEntryValidator.isValidDate("2028-02-29"));
        assertFalse(WeightEntryValidator.isValidDate("2026-02-29"));
        assertFalse(WeightEntryValidator.isValidDate(""));
        assertFalse(WeightEntryValidator.isValidDate(null));
    }

    // Added for CS-499 final review: Verify unchanged weight.
    @Test
    public void unchangedWeightReturnsZero() {
        assertEquals(
                0.0,
                WeightEntryValidator.changeFromPrevious(180, 180),
                0.00001);
    }
}
