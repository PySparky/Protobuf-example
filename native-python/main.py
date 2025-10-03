import gen.person_pb2 as pb
p = pb.Person(id="p3", name="Carol", age=35)
raw = p.SerializeToString()  # bytes you could put into a DataFrame's BinaryType column
