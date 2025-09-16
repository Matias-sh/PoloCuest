package com.cocido.polocuest.shared.data.remote.dto

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

@Serializable
data class SectorDto(
    val id: Long,
    val name: String,
    val description: String?,
    val slug: String,
    val order: Int?,
    @SerialName("image_url") val imageUrl: String?
)

@Serializable
data class QuizDto(
    val id: Long,
    @SerialName("sector_id") val sectorId: Long,
    val title: String,
    @SerialName("time_limit_seconds") val timeLimitSeconds: Int,
    val questions: List<QuestionDto>
)

@Serializable
data class QuestionDto(
    val id: Long,
    @SerialName("quiz_id") val quizId: Long,
    val text: String,
    val type: String,
    val order: Int,
    val choices: List<ChoiceDto>
)

@Serializable
data class ChoiceDto(
    val id: Long,
    @SerialName("question_id") val questionId: Long,
    val text: String,
    @SerialName("is_correct") val isCorrect: Boolean
)

@Serializable
data class AttemptRequest(
    @SerialName("quiz_id") val quizId: Long,
    @SerialName("sector_id") val sectorId: Long,
    @SerialName("started_at") val startedAt: String,
    @SerialName("finished_at") val finishedAt: String,
    @SerialName("elapsed_seconds") val elapsedSeconds: Int,
    @SerialName("answers") val answers: List<AnswerDto>
)

@Serializable
data class AnswerDto(
    @SerialName("question_id") val questionId: Long,
    @SerialName("choice_ids") val choiceIds: List<Long>
)

@Serializable
data class AttemptResponse(
    val id: Long,
    val score: Int,
    @SerialName("user_total_points") val userTotalPoints: Int
)