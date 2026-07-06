function PostCard({ post }) {
  return (
    <div className="post">

      <h4>{post.username}</h4>

      <p>{post.content}</p>

      <small>
        {post.created_at}
      </small>

    </div>
  );
}

export default PostCard;