package com.example.weighttrackerjustincarloflorida;

import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.time.format.ResolverStyle;

/**
 * Developer: Justin Carlo Florida
 * Course: CS-499 Computer Science Capstone
 * Enhancement One (2026): New reusable weight and date validation rules.
 * CS-499 Enhancement One: Shared weight-entry and goal validation.
 * CS-499 Module Seven: Final Project Submission and ePortfolio Preparation
 * CS-499 Final review: Reviewed shared validation rules and weight-change
 * calculations for consistency across the application.
 * Purpose: Keep input rules consistent between Android screens and SQLite writes.
 * Decision: A separate, Android-independent class can be unit tested without an emulator.
 */
public final class WeightEntryValidator {
    private static final DateTimeFormatter ISO_DATE =
            DateTimeFormatter.ISO_LOCAL_DATE.withResolverStyle(ResolverStyle.STRICT);

    private static final DateTimeFormatter US_DATE =
            DateTimeFormatter.ofPattern("MM/dd/uuuu").withResolverStyle(ResolverStyle.STRICT);

    private WeightEntryValidator() { }

    // CS-499 Enhancement One: Reject zero, negative, excessive, and non-finite weights.
    public static boolean isValidWeight(double weight) {
        return Double.isFinite(weight) && weight > 0 && weight <= 1400;
    }

    // CS-499 Enhancement One: Validate real calendar dates in supported formats.
    public static boolean isValidDate(String date) {
        if (date == null || date.isEmpty()) return false;
        try {
            LocalDate.parse(date, ISO_DATE);
            return true;
        } catch (DateTimeParseException ignored) {
            try {
                LocalDate.parse(date, US_DATE);
                return true;
            } catch (DateTimeParseException exception) {
                return false;
            }
        }
    }

    // CS-499 Enhancement One: Return signed change compared with an older entry.
    public static double changeFromPrevious(double current, double previous) {
        if (!isValidWeight(current) || !isValidWeight(previous)) {
            throw new IllegalArgumentException("Both weights must be valid.");
        }
        return current - previous;
    }
}
