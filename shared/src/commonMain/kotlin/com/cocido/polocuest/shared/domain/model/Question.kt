package com.cocido.polocuest.shared.domain.model

import kotlinx.serialization.Serializable

@Serializable
data class Question(
    val id: Long = 0,
    val quizId: Long,
    val text: String,
    val type: QuestionType,
    val orderIndex: Int,
    val choices: List<Choice> = emptyList()
)

@Serializable
enum class QuestionType {
    SINGLE,
    MULTIPLE
}