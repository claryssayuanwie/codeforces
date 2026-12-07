fun solve(): Int{
    val (h,m) = readLine()!!.split(" ").map { it.toInt() }
    val hr = 24 - (h%24)
    val min = 60 - m
    val total_min = min + 60*(hr-1)
    return total_min
}
fun main(){
    val t = readLine()!!.toInt()
    repeat(t) {
        println(solve())
    }
}