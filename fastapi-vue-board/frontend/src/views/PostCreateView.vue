<template>
  <div class="create-container">
    <header class="create-header reveal">
      <p class="subtitle">NEW POST</p>
      <h1 class="title">게시글을<br>작성하세요!</h1>
    </header>
    <div class="form-card card reveal" style="--index: 1">
      <div class="input-group">
        <label>제목</label>
        <input type="text" v-model="post.title" placeholder="제목을 입력하세요" class="styled-input">
      </div>

      <div class="input-row">
        <div class="input-group">
          <label>직무 분야</label>
          <select v-model="post.job_category" class="styled-select">
            <option value="">분야 선택</option>
            <option value="백엔드">백엔드</option>
            <option value="프론트엔드">프론트엔드</option>
            <option value="기획">기획</option>
            <option value="디자인">디자인</option>
            <option value="개발">개발</option>
            <option value="질문">질문</option>
            <option value="정보">정보</option>
          </select>
        </div>

        <div class="input-group">
          <label>지역 (대분류)</label>
          <select v-model="selectedCity" @change="handleCityChange" class="styled-select">
            <option value="">지역 선택</option>
            <option v-for="(districts, city) in locationOptions" :key="city" :value="city">
              {{ city }}
            </option>
          </select>
        </div>

        <div class="input-group">
          <label>지역 (소분류)</label>
          <select v-model="selectedDistrict" :disabled="!selectedCity" class="styled-select">
            <option value="">소분류 선택</option>
            <option v-for="district in locationOptions[selectedCity]" :key="district" :value="district">
              {{ district }}
            </option>
          </select>
        </div>
      </div>

      <div class="input-group">
        <label>내용</label>
        <textarea v-model="post.content" rows="10" placeholder="내용을 상세히 입력해주세요" class="styled-textarea"></textarea>
      </div>

      <div class="actions">
        <button class="cancel-btn" @click="$router.back()">취소</button>
        <button class="submit-btn" @click="submitPost">작성 완료</button>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      post: {
        title: '',
        content: '',
        job_category: '',
        region: '' // 서버에는 '서울 송파구' 형태로 합쳐서 전송
      },
      // 지역 선택을 위한 데이터
      selectedCity: '',
      selectedDistrict: '',
      locationOptions: {
        '서울': ['강남구', '송파구', '서초구', '마포구', '영등포구'],
        '경기': ['판교', '수원시', '용인시', '고양시'],
        '원격': ['재한없음']
      }
    }
  },
  created() {
    // 1. 토큰을 가져옵니다. 
    // (이전 질문에서 access_token이라고 하셨으니 그대로 유지합니다)
    const token = localStorage.getItem('access_token');
    const payload = JSON.parse(atob(token.split('.')[1]));
    console.log(payload)

    // 2. [로그인 체크] 토큰이 아예 없는 경우
    if (!token) {
      alert("로그인이 필요한 서비스입니다.");
      this.$router.push('/login');
      return; // ★ 여기서 return을 안 하면 아래 split 코드가 실행되면서 화면이 뻗습니다.
    }

    // 3. [화면 안 보임 방지] 토큰이 있을 때만 안전하게 데이터 파싱
    try {
      const parts = token.split('.');
      if (parts.length !== 3) {
        throw new Error("Invalid Token Format");
      }

      // 데이터 디코딩
      const payload = JSON.parse(atob(parts[1]));

      // author_id 설정
      if (payload && payload.sub) {
        this.post.author_id = payload.sub;
      } else {
        console.warn("Payload에 user_id가 없습니다.");
      }

      // 여기까지 성공적으로 내려와야 에러 없이 UI가 렌더링됩니다.
    } catch (e) {
      // 토큰이 이상한 경우 (로그인 정보 불일치)
      console.error("토큰 처리 중 오류:", e);
      alert("로그인 세션이 유효하지 않습니다.");
      this.$router.push('/login');
      // 여기서도 return을 넣어 아래쪽이 실행되지 않게 합니다.
      return;
    }
  },
  mounted() {
    this.initReveal();
  },
  methods: {
    initReveal() {
      const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) entry.target.classList.add("is-visible");
        });
      }, { threshold: 0.1 });
      document.querySelectorAll(".reveal").forEach(el => observer.observe(el));
    },
    // PostCreateView.vue 의 methods 부분
    async savePost() {
      const token = localStorage.getItem('access_token');

      if (!token) {
        alert("로그인 정보가 없습니다.");
        return;
      }

      // 1. 토큰에서 유저 ID를 추출해야 하지만, 
      // 우선 백엔드 스키마 규격에 맞춰 임시로 1(또는 실제 유저ID)을 넣어 테스트합니다.
      // 실제로는 백엔드에서 토큰을 파싱해 author_id를 채워주는게 정석입니다.
      const postData = {
        title: this.post.title,
        content: this.post.content,
        job_category: this.post.job_category,
        region: this.selectedCity, // 스키마에 region으로 되어있으므로 city 대신 region 사용
        author_id: 1 // 🔥 이 필드가 빠져서 422 에러가 났던 겁니다!
      };

      try {
        const response = await axios.post('http://localhost:8000/posts', postData, {
          headers: {
            Authorization: `Bearer ${token}`
          }
        });
        alert("게시글이 등록되었습니다!");
        this.$router.push('/posts');
      } catch (error) {
        console.error("상세 에러 확인:", error.response?.data);
        // 에러 메시지에 author_id 관련 내용이 있는지 확인해보세요.
        alert("등록 실패: " + JSON.stringify(error.response?.data?.detail));
      }
    },
    // 게시글 저장 버튼 클릭 시 실행되는 함수 (예: submitPost)
    async submitPost() {
      // 유효성 검사
      if (!this.post.title || !this.post.content || !this.post.job_category) {
        alert("제목, 내용, 직무 분야를 모두 입력해주세요.");
        return;
      }

      const token = localStorage.getItem('access_token');
      if (!token) {
        alert("로그인 세션이 만료되었습니다. 다시 로그인해주세요.");
        this.$router.push('/login');
        return;
      }

      // ✅ this.postData → this.post 로 수정, region도 합쳐서 전송
      const postData = {
        title: this.post.title,
        content: this.post.content,
        job_category: this.post.job_category,
        region: this.selectedDistrict
          ? `${this.selectedCity} ${this.selectedDistrict}`
          : this.selectedCity,
        author_id: this.post.author_id
      };

      try {
        await axios.post('http://localhost:8000/posts', postData, {
          headers: {
            Authorization: `Bearer ${token}`
          }
        });
        alert("게시글이 성공적으로 등록되었습니다.");
        this.$router.push('/posts');
      } catch (error) {
        // ✅ 에러 상세 내용 출력해서 원인 파악
        console.error("에러 발생:", error.response?.data);
        alert("게시글 저장 실패: " + JSON.stringify(error.response?.data?.detail));
      }
    }
  }
}
</script>

<style scoped>
/* 기존 디자인 시스템 테마 유지 */
.create-container {
  max-width: 850px;
  margin: 0 auto;
  padding: 60px 40px;
  font-family: 'Pretendard', sans-serif;
}

.create-header {
  margin-bottom: 40px;
}

.title {
  font-size: 32px;
  font-weight: 800;
  color: #1a1a1a;
  line-height: 1.3;
}

.subtitle {
  color: #a68b6a;
  font-weight: 700;
  margin-bottom: 10px;
}

.form-card {
  padding: 40px;
  background: white;
  border-radius: 30px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.03);
}

/* input-row를 3컬럼으로 변경하여 소분류 칸 확보 */
.input-row {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 20px;
}

.input-group {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 25px;
}

label {
  font-size: 14px;
  font-weight: 700;
  color: #5d4037;
  padding-left: 5px;
}

.styled-input,
.styled-select,
.styled-textarea {
  border: none;
  background: #f8f6f3;
  padding: 16px 20px;
  border-radius: 14px;
  font-size: 15px;
  outline: none;
  transition: 0.3s;
}

.styled-input:focus,
.styled-textarea:focus {
  background: #f0ede9;
  box-shadow: inset 0 0 0 2px #d7ccc8;
}

.styled-textarea {
  min-height: 250px;
  resize: none;
  line-height: 1.6;
}

.button-group {
  display: flex;
  gap: 15px;
  margin-top: 20px;
}

.cancel-btn {
  flex: 1;
  padding: 16px;
  border-radius: 16px;
  font-weight: 700;
  font-size: 16px;
  cursor: pointer;
  transition: 0.3s;
  border: none;
}

.submit-btn {
  flex: 1;
  padding: 16px;
  border-radius: 16px;
  font-weight: 700;
  font-size: 16px;
  cursor: pointer;
  transition: 0.3s;
  border: none;
}

.cancel-btn {
  background: #eee;
  color: #777;
}

.submit-btn {
  background: #5d4037;
  color: white;
}

.submit-btn:hover {
  background: #3e2723;
  transform: translateY(-3px);
}

/* 애니메이션 */
.reveal {
  opacity: 0;
  transform: translateY(2rem);
  filter: blur(8px);
  transition: all 0.8s ease-out;
}

.reveal.is-visible {
  opacity: 1;
  transform: translateY(0);
  filter: blur(0);
}
</style>