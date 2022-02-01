# Now let's write Jump search algorithm. written from me.

def Jump_Search(arr, s, l, k, r_p):

	# arr = This is the array.
	# s = This is the actual node whose i'm finding out.
	# l = This is length of the array.
	# k = This is Jumping parameter.
	# r_p = This is the real position in the real array.

	assert k>0 and k==int(k), 'K should be greater than 0 and also k should be integer.'
	n = int(l/k)+1


	for i in range(1, n+1):

		if (i*k)>len(arr)-1:

			arr = arr[((i-1)*k):]
			r_p += ((i-1)*k)

			if int(len(arr)/10)==0:
				k = 1
				return Jump_Search(arr, s, len(arr), k, r_p)

			else:
				return Jump_Search(arr, s, len(arr), int(len(arr)/10), r_p)
		elif arr[(i*k)]>s:

			arr = arr[((i-1)*k):(i*k)]
			r_p += ((i-1)*k)

			if int(len(arr)/10)==0:
				k = 1
				return Jump_Search(arr, s, len(arr), k, r_p)

			else:
				return Jump_Search(arr, s, len(arr), int(len(arr)/10), r_p)
		elif arr[(i*k)]==s:
			r_p += (i*k)
			return "This is your number", arr[(i*k)], "and this is your number position: ", r_p


	return "Your value does not exist in this array."



arr = [i for i in range(13,100000)]
print(Jump_Search(arr, 99999, len(arr), len(arr)//10, 0))