package com.cocido.polocuest.shared.domain.usecase

import com.cocido.polocuest.shared.domain.model.Question
import com.cocido.polocuest.shared.domain.model.Choice

class CalculateScoreUseCase {

    operator fun invoke(
        questions: List<Question>,
        answers: Map<Long, List<Long>>, // questionId -> choiceIds
        elapsedSeconds: Int,
        timeLimitSeconds: Int
    ): Int {
        val correctAnswers = questions.count { question ->
            val selectedChoices = answers[question.id] ?: emptyList()
            val correctChoices = question.choices.filter { it.isCorrect }.map { it.id }

            selectedChoices.sorted() == correctChoices.sorted()
        }

        val baseScore = correctAnswers * 100
        val timeBonus = calculateTimeBonus(elapsedSeconds, timeLimitSeconds)

        return baseScore + timeBonus
    }

    private fun calculateTimeBonus(elapsedSeconds: Int, timeLimitSeconds: Int): Int {
        if (elapsedSeconds >= timeLimitSeconds) return 0

        val timeRatio = elapsedSeconds.toFloat() / timeLimitSeconds.toFloat()
        return when {
            timeRatio <= 0.3f -> 50 // Muy rápido
            timeRatio <= 0.5f -> 30 // Rápido
            timeRatio <= 0.7f -> 20 // Moderado
            timeRatio <= 0.9f -> 10 // Un poco lento
            else -> 5 // Muy lento pero dentro del límite
        }
    }
}