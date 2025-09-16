package com.cocido.polocuest.shared.data.mapper

import com.cocido.polocuest.shared.data.remote.dto.*
import com.cocido.polocuest.shared.domain.model.*
import com.cocido.polocuest.shared.database.User as DbUser
import com.cocido.polocuest.shared.database.Sector as DbSector
import com.cocido.polocuest.shared.database.Quiz as DbQuiz
import com.cocido.polocuest.shared.database.Question as DbQuestion
import com.cocido.polocuest.shared.database.Choice as DbChoice
import com.cocido.polocuest.shared.database.Attempt as DbAttempt
import kotlinx.datetime.Clock

fun UserDto.toDomain(): User = User(
    id = id,
    googleSub = googleSub,
    displayName = displayName,
    email = email,
    photoUrl = photoUrl,
    totalPoints = totalPoints,
    createdAt = Clock.System.now().toEpochMilliseconds(),
    updatedAt = Clock.System.now().toEpochMilliseconds()
)

fun SectorDto.toDomain(): Sector = Sector(
    id = id,
    name = name,
    description = description,
    slug = slug,
    orderIndex = order,
    imageUrl = imageUrl
)

fun QuizDto.toDomain(): Quiz = Quiz(
    id = id,
    sectorId = sectorId,
    title = title,
    timeLimitSeconds = timeLimitSeconds,
    questions = questions.map { it.toDomain() }
)

fun QuestionDto.toDomain(): Question = Question(
    id = id,
    quizId = quizId,
    text = text,
    type = if (type == "single") QuestionType.SINGLE else QuestionType.MULTIPLE,
    orderIndex = order,
    choices = choices.map { it.toDomain() }
)

fun ChoiceDto.toDomain(): Choice = Choice(
    id = id,
    questionId = questionId,
    text = text,
    isCorrect = isCorrect,
    orderIndex = 0
)

fun LeaderboardResponse.toDomain(): Leaderboard = Leaderboard(
    scope = if (scope == "global") LeaderboardScope.GLOBAL else LeaderboardScope.SECTOR,
    sectorId = sectorId,
    entries = entries.map { it.toDomain() }
)

fun LeaderboardEntryDto.toDomain(): LeaderboardEntry = LeaderboardEntry(
    rank = rank,
    user = user.toDomain(),
    score = score,
    sectorsCompleted = sectorsCompleted
)

// Database to Domain
fun DbUser.toDomain(): User = User(
    id = id,
    googleSub = google_sub,
    displayName = display_name,
    email = email,
    photoUrl = photo_url,
    totalPoints = total_points.toInt(),
    createdAt = created_at,
    updatedAt = updated_at
)

fun DbSector.toDomain(): Sector = Sector(
    id = id,
    name = name,
    description = description,
    slug = slug,
    orderIndex = order_index?.toInt(),
    imageUrl = image_url,
    isActive = is_active == 1L
)