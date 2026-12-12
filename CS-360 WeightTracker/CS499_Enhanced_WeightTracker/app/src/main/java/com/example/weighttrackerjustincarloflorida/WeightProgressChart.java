package com.example.weighttrackerjustincarloflorida;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.util.AttributeSet;
import android.view.View;
import java.util.ArrayList;
import java.util.List;

/**
 * Developer: Justin Carlo Florida
 * Course: CS-499 Computer Science Capstone
 * Enhancement One (2026): New dependency-free trend visualization.
 * CS-499 Enhancement One: Lightweight, dependency-free weight trend visualization.
 * CS-499 Module Seven: Final Project Submission and ePortfolio Preparation
 * CS-499 Final review: Reviewed weight-trend visualization while preserving
 * the lightweight, dependency-free chart implementation.
 * Decision: A custom View displays weight trends without adding a chart library.
 * Data is supplied oldest-to-newest by DashboardActivity for the signed-in user.
 */
public class WeightProgressChart extends View {
    private final Paint linePaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint dotPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint textPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private List<Double> weights = new ArrayList<>();

    public WeightProgressChart(Context context, AttributeSet attrs) {
        super(context, attrs);
        linePaint.setColor(Color.rgb(35, 140, 136));
        linePaint.setStrokeWidth(5f);
        dotPaint.setColor(Color.rgb(35, 140, 136));
        textPaint.setColor(Color.DKGRAY);
        textPaint.setTextSize(28f);
    }

    // CS-499 Enhancement One: Refresh the chart when history records change.
    public void setWeights(List<Double> entries) {
        weights = new ArrayList<>(entries);
        invalidate();
    }

    // CS-499 Enhancement One: Draw the chronological weight trend.
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        if (weights.size() < 2) {
            canvas.drawText("Add at least 2 entries to see your trend", 16, getHeight()/2f, textPaint);
            return;
        }
        double min = Double.POSITIVE_INFINITY, max = Double.NEGATIVE_INFINITY;
        for (double weight : weights) { min = Math.min(min, weight); max = Math.max(max, weight); }
        double range = Math.max(1.0, max - min);
        float left = 22f, right = Math.max(left + 1, getWidth() - 22f);
        float top = 24f, bottom = Math.max(top + 1, getHeight() - 24f);
        float prevX = 0, prevY = 0;
        for (int i = 0; i < weights.size(); i++) {
            float x = left + (right-left)*i/(weights.size()-1);
            float y = bottom - (float)((weights.get(i)-min)/range)*(bottom-top);
            if (i > 0) canvas.drawLine(prevX, prevY, x, y, linePaint);
            canvas.drawCircle(x, y, 6f, dotPaint);
            prevX = x; prevY = y;
        }
    }
}
