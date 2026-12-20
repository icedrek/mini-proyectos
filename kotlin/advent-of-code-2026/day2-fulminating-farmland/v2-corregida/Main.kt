/*
URL: https://adventofcode.com/2026/day/2
--- Day 2: Fulminating Farmland ---
You ride the train to its first stop: a large farm surrounded by fields. The Elves explain that you're not actually here for anything the farm grows; apparently, this farm also collects thunder from passing storms. This explains the surprisingly rumbly crates being loaded onto the train.

In an attempt to distance yourself from the noise, you take a walk and explore some of the farm. After a few minutes, you come across some Elves tinkering with an interesting-looking robot.

From a brief conversation, you learn that the robot's job is to follow a long series of colorful waypoints, automatically watering, fertilizing, and weeding as it travels. The Elves are trying to figure out how far the robot's current program will take it.

The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. So, the first few waypoints look like this:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the very next waypoint of the indicated color. So, if the robot were at a red waypoint, an instruction of o would cause it to travel a distance of 1 (to the waypoint directly in front of it), while an instruction of r would cause it to travel a distance of 6 before it found the next red waypoint.

For example, using ^ to mark the robot's current position, suppose the robot had a program of obbvb:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ initial robot position

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ robot travels distance 1 to next orange waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 3 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ robot travels distance 6 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ robot travels distance 1 to next violet waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ robot travels distance 5 to next blue waypoint
After these instructions, the robot has traveled a total distance of 16.

Here are a few more examples:

A robot with program roygbv would travel a total distance of 11.
A robot with program vbgyor would travel a total distance of 30.
A robot with program vvvvvv would travel a total distance of 35.
However, the robot's actual program is much longer. Starting at a red waypoint, what distance would the program cause the robot to travel?
 */

import java.io.File

private const val ORD_SEQUENCE = "roygbv"

fun main() {
    runTests()

    val inputFile = File("input_day2.txt")
    if (inputFile.exists()) {
        val sequenceInput = inputFile.readText().trim()
        val totalDistance = getRoute(ORD_SEQUENCE, sequenceInput)
        println("Input real - Distancia: $totalDistance")
    } else {
        println("Aviso: no se ha encontrado 'input_day2.txt' en el directorio actual.")
    }
}

fun getRoute(iSequence: String, sequence: String): Int {
    val cleanSequence = sequence.trim()
    if (cleanSequence.isEmpty()) return 0

    val maxLen = iSequence.length
    var index = iSequence.indexOf(cleanSequence[0])

    var distance = if (index != 0) index else maxLen

    for (c in cleanSequence.drop(1)) {
        val newIndex = iSequence.indexOf(c)

        val step = (newIndex - index).mod(maxLen)
        distance += if (step == 0) maxLen else step
        index = newIndex
    }

    return distance
}

fun runTests() {
    val expectedCases = mapOf(
        "obbvb" to 16, "roygbv" to 11, "vbgyor" to 30, "vvvvvv" to 35
    )

    for ((input, expected) in expectedCases) {
        val actual = getRoute(ORD_SEQUENCE, input)
        if (actual == expected) {
            println("✅ OK: getRoute('$input') == $actual")
        } else {
            println("❌ KO: getRoute('$input') -> obtenido $actual, esperado $expected")
        }
    }
}