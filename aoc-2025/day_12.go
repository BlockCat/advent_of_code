package main

import (
	"fmt"
	"math/bits"
	"strconv"
	"strings"
	"time"
)

type D12Input struct {
	presents []D12Present
	regions  []D12Region
}

func main() {

	var input, err = readFile(12)

	if err != nil {
		fmt.Println("Error reading file:", err)
		return
	}

	start := time.Now()

	preprocessed := d12preprocess(input)

	preprocessTime := time.Now().Sub(start)

	start = time.Now()

	ex1 := d12ex1(preprocessed)

	ex1elapsed := time.Now().Sub(start)

	fmt.Printf("Ex 1: %d\n", ex1)

	start = time.Now()

	ex2 := d12ex2(preprocessed)

	ex2elapsed := time.Now().Sub(start)

	fmt.Printf("Ex 2: %d\n", ex2)

	fmt.Printf("Preprocess: %s\n", preprocessTime.String())
	fmt.Printf("Ex1 time: %s\n", ex1elapsed.String())
	fmt.Printf("Ex2 time: %s\n", ex2elapsed.String())

}

func d12preprocess(input string) D12Input {
	lines := strings.Split(input, "\n\n")

	presentBlocks := lines[0 : len(lines)-1]
	regionBlocks := strings.Split(lines[len(lines)-1], "\n")

	presents := make([]D12Present, len(presentBlocks))
	regions := make([]D12Region, len(regionBlocks))

	for i, block := range presentBlocks {
		lines := strings.Split(block, "\n")
		var present [3]uint8
		for j, line := range lines[1:] {
			for k, r := range line {
				switch r {
				case '#':
					present[j] |= 1 << k
				case '.':

				default:
					panic(fmt.Sprint("Unknown values", block, j, k))
				}
			}
		}
		presents[i] = D12Present{line: present}
	}

	for i, block := range regionBlocks {
		s1 := strings.Split(block, ": ")

		sl := strings.Split(s1[0], "x")
		w, _ := strconv.Atoi(sl[0])
		h, _ := strconv.Atoi(sl[1])

		sr := strings.Split(s1[1], " ")

		required := make([]int, len(presents))

		for j, presentIndex := range sr {
			q, _ := strconv.Atoi(presentIndex)
			required[j] = q
		}

		regions[i] = D12Region{
			width:    w,
			height:   h,
			required: required,
		}

	}

	return D12Input{
		presents: presents,
		regions:  regions,
	}

}

func d12ex1(input D12Input) int {
	counter := 0

	for _, region := range input.regions {
		if d12isOk(&region, &input.presents) {
			counter++
		}
	}

	return counter
}

func d12isOk(region *D12Region, presents *[]D12Present) bool {
	capacity := region.Capacity()
	requiredSpace := 0
	for pid, q := range *&region.required {
		requiredSpace += (*presents)[pid].Space() * q
	}
	if requiredSpace > capacity {
		return false
	}
	var state D12State
	return d12dfs(region, state, region.required)
}

func d12dfs(region *D12Region, state D12State, required []int) bool {
}

func d12ex2(input D12Input) int {

	return 0
}

type D12State struct {
	state []int
}

type D12Region struct {
	width    int
	height   int
	required []int
}

func (r *D12Region) Capacity() int {
	return r.width * r.height
}

// always 3x3
type D12Present struct {
	line [3]uint8
}

func (r *D12Present) Space() int {
	return bits.OnesCount8(r.line[0]) + bits.OnesCount8(r.line[1]) + bits.OnesCount8(r.line[2])
}

func (r *D12Present) RotateLeft90() D12Present {
	var newLine [3]uint8

	newLine[0] = (r.line[0]&0b001)<<2 | (r.line[1]&0b001)<<1 | (r.line[2] & 0b001)
	newLine[1] = (r.line[0]&0b010)<<1 | (r.line[1] & 0b010) | (r.line[2]&0b010)>>1
	newLine[2] = (r.line[0] & 0b100) | (r.line[1]&0b100)>>1 | (r.line[2]&0b100)>>2

	return D12Present{
		line: newLine,
	}
}
func (r *D12Present) RotateRight90() D12Present {
	var newLine [3]uint8

	newLine[0] = (r.line[2] & 0b100) | (r.line[1]&0b100)>>1 | (r.line[0]&0b100)>>2
	newLine[1] = (r.line[2]&0b010)<<1 | (r.line[1] & 0b010) | (r.line[0]&0b010)>>1
	newLine[2] = (r.line[2]&0b001)<<2 | (r.line[1]&0b001)<<1 | (r.line[0] & 0b001)

	return D12Present{
		line: newLine,
	}
}
func (r *D12Present) Rotate180() D12Present {
	var newLine [3]uint8

	newLine[0] = (r.line[2]&0b100)>>2 | (r.line[2] & 0b010) | (r.line[2]&0b001)<<2
	newLine[1] = (r.line[1]&0b100)>>2 | (r.line[1] & 0b010) | (r.line[1]&0b001)<<2
	newLine[2] = (r.line[0]&0b100)>>2 | (r.line[0] & 0b010) | (r.line[0]&0b001)<<2

	return D12Present{
		line: newLine,
	}
}
func (r *D12Present) Flip() D12Present {
	var newLine [3]uint8

	newLine[0] = (r.line[0]&0b100)>>2 | (r.line[0] & 0b010) | (r.line[0]&0b001)<<2
	newLine[1] = (r.line[1]&0b100)>>2 | (r.line[1] & 0b010) | (r.line[1]&0b001)<<2
	newLine[2] = (r.line[2]&0b100)>>2 | (r.line[2] & 0b010) | (r.line[2]&0b001)<<2

	return D12Present{
		line: newLine,
	}
}
