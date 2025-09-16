package com.cocido.polocuest.shared.domain.repository

import com.cocido.polocuest.shared.domain.model.Quiz
import com.cocido.polocuest.shared.domain.model.Attempt

interface QuizRepository {
    suspend fun getQuizBySector(sectorId: Long): Result<Quiz>
    suspend fun submitAttempt(attempt: Attempt): Result<Attempt>
    suspend fun getAttemptsByUser(userId: Long): List<Attempt>
    suspend fun getBestAttemptForSector(userId: Long, sectorId: Long): Attempt?
    suspend fun syncPendingAttempts(): Result<Unit>
}