day = 12
dayString = day |> Integer.to_string() |> String.pad_leading(2, "0")
file = "./_2025/src/day#{dayString}/example.txt"

IO.puts("Day #{day}")

defmodule AOC do
  def read_input(filePath) do
    [puzzles | pieces] =
      File.read!(filePath)
      |> String.split("\n\n")
      |> Enum.reverse()

    fmt_puzzles =
      puzzles
      |> String.split("\n")
      |> Enum.reject(fn p -> p == "" end)
      |> Enum.map(fn line ->
        String.split(line, ":", trim: true)
      end)
      |> Enum.map(fn [dims, piece_counts] ->
        {dims
         |> String.split("x", trim: true)
         |> Enum.map(&String.to_integer/1)
         |> List.to_tuple(),
         piece_counts
         |> String.split(" ", trim: true)
         |> Enum.map(&String.to_integer/1)}
      end)

    fmt_pieces =
      pieces
      |> Enum.map(fn piece ->
        piece
        |> String.split("\n", trim: true)
        |> Enum.map(fn line ->
          line
          |> String.graphemes()
          |> Enum.map(fn c -> c == "#" end)
        end)
      end)

    {fmt_puzzles, fmt_pieces}
  end

  def solve({{max_width, max_height}, pieces_to_use}, pieces) do
    IO.inspect({max_width, max_height, pieces_to_use})
    false
  end
end

{puzzles, pieces} = AOC.read_input(file)

part1 =
  puzzles
  |> Enum.filter(fn puzzle ->
    AOC.solve(puzzle, pieces)
  end)
  |> Enum.count()

IO.puts("Part 1: #{part1}")
part2 = 0

# 420257875695750
IO.puts("Part 2: #{part2}")
